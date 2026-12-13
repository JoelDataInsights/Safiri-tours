from django.conf import settings
from django.db import models

# Create your models here.

class Booking(models.Model):
    STATUS_CHOICES = [
            ('pending', 'Pending review'),
            ('awaiting_payment', 'Confirmed, awaiting payment'),
            ('paid', 'Paid'),
            ('cancelled', 'Cancelled'),
        ]
        
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='bookings',
    )
    package = models.ForeignKey(
        'Package', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='bookings',
    )
    name = models.CharField(max_length=100)
    email = models.EmailField()
    travel_date = models.DateField()
    destination = models.CharField(max_length=100)
    persons = models.PositiveIntegerField(default=1)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    amount_due = models.PositiveIntegerField(null=True, blank=True, help_text='Amount in KES, set by the agent')
    is_confirmed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.destination} ({self.travel_date})'

    @property
    def amount_paid(self):
        total = self.payments.filter(status='success').aggregate(
            total=models.Sum('amount'))['total']
        return total or 0

    @property
    def balance(self):
        return (self.amount_due or 0) - self.amount_paid

    @property
    def is_fully_paid(self):
        return bool(self.amount_due) and self.balance <= 0


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'

class Package(models.Model):
    CATEGORY_CHOICES = [
        ('safari', 'Wild Kenya'),
        ('beach', 'Coastal Escapes'),
        ('staycation', 'Local Getaways'),
    ]

    title = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='safari')
    location = models.CharField(max_length=100, help_text='e.g. Maasai Mara, Kenya')
    description = models.TextField()
    price = models.PositiveIntegerField(help_text='Price per person in KES')
    days = models.PositiveIntegerField(default=1)
    max_persons = models.PositiveIntegerField(default=2)
    image = models.ImageField(upload_to='packages/', blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class Payment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled by customer'),
    ]

    booking = models.ForeignKey(Booking, on_delete=models.PROTECT, related_name='payments')
    provider = models.CharField(max_length=20, default='mpesa')
    phone = models.CharField(max_length=15)
    amount = models.PositiveIntegerField(help_text='Amount in KES')
    merchant_request_id = models.CharField(max_length=100, blank=True)
    checkout_request_id = models.CharField(max_length=100, unique=True, null=True, blank=True)
    receipt_number = models.CharField(max_length=30, unique=True, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    result_code = models.IntegerField(null=True, blank=True)
    result_desc = models.CharField(max_length=255, blank=True)
    raw_callback = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.provider} {self.amount} KES - {self.status} (booking {self.booking_id})'

    