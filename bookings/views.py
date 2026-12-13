from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from . import mpesa
from .forms import BookingForm, ContactForm, RegisterForm
from .models import Booking, Package, Payment


def home(request):
    return render(request, 'bookings/index.html',
                  {'packages': Package.objects.filter(is_active=True)[:6]})

def about(request):
    return render(request, 'bookings/about.html')

def services(request):
    return render(request, 'bookings/services.html')

def packages(request):
    category = request.GET.get('category')
    qs = Package.objects.filter(is_active=True)
    if category in dict(Package.CATEGORY_CHOICES):
        qs = qs.filter(category=category)
    else:
        category = None
    return render(request, 'bookings/packages.html', {
        'packages': qs,
        'categories': Package.CATEGORY_CHOICES,
        'active_category': category,
    })

def blog(request):
    return render(request, 'bookings/blog.html')

def destination(request):
    return render(request, 'bookings/destination.html')

def tour(request):
    return render(request, 'bookings/tour.html')


@login_required
def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            # Price is always calculated on the server, never taken from the browser.
            if booking.package:
                booking.amount_due = booking.package.price * booking.persons
            booking.save()
            messages.success(
                request,
                'Thank you! Your booking request has been received. '
                'We will confirm it shortly and you can then pay from your dashboard.'
            )
            return redirect('bookings:dashboard')
    else:
        form = BookingForm(initial={'package': request.GET.get('package')})
    return render(request, 'bookings/booking.html', {'form': form})


def gallery(request):
    return render(request, 'bookings/gallery.html')

def guides(request):
    return render(request, 'bookings/guides.html')

def testimonial(request):
    return render(request, 'bookings/testimonial.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message sent. We will reply shortly.')
            return redirect('bookings:contact')
    else:
        form = ContactForm()
    return render(request, 'bookings/contact.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your account has been created.')
            return redirect('bookings:dashboard')
    else:
        form = RegisterForm()
    return render(request, 'bookings/register.html', {'form': form})


@login_required
def dashboard(request):
    my_bookings = Booking.objects.filter(user=request.user)
    today = timezone.localdate()
    context = {
        'bookings': my_bookings,
        'total': my_bookings.count(),
        'confirmed': my_bookings.filter(status__in=['awaiting_payment', 'paid']).count(),
        'pending': my_bookings.filter(status='pending').count(),
        'next_trip': (
            my_bookings
            .filter(travel_date__gte=today)
            .exclude(status='cancelled')
            .order_by('travel_date')
            .first()
        ),
    }
    return render(request, 'bookings/dashboard.html', context)


@login_required
def pay(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    if booking.status != 'awaiting_payment' or not booking.amount_due:
        messages.error(request, 'This booking is not ready for payment yet.')
        return redirect('bookings:dashboard')
    return render(request, 'bookings/pay.html', {'booking': booking})


@login_required
@require_POST
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    if booking.status in ('pending', 'awaiting_payment'):
        booking.status = 'cancelled'
        booking.save(update_fields=['status'])
        messages.success(request, 'Your booking has been cancelled.')
    elif booking.status == 'paid':
        messages.error(
            request,
            'This booking is already paid. Please contact us to cancel or request a refund.'
        )
    else:
        messages.info(request, 'This booking is already cancelled.')
    return redirect('bookings:dashboard')


@login_required
@require_POST
def pay_mpesa(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)

    if booking.status != 'awaiting_payment' or booking.balance <= 0:
        return JsonResponse({'error': 'This booking is not ready for payment.'}, status=400)

    # One in-flight payment at a time (2 minute window) to stop double taps.
    recent = timezone.now() - timedelta(minutes=2)
    if booking.payments.filter(status='pending', created_at__gte=recent).exists():
        return JsonResponse({'error': 'A payment prompt was just sent. Check your phone.'}, status=429)

    try:
        phone = mpesa.normalize_phone(request.POST.get('phone'))
    except ValueError as e:
        return JsonResponse({'error': str(e)}, status=400)

    amount = booking.balance   # always from the database, never from the browser
    try:
        data = mpesa.stk_push(phone, amount, f'SAFIRI{booking.pk}')
    except mpesa.MpesaError as e:
        return JsonResponse({'error': str(e)}, status=502)

    payment = Payment.objects.create(
        booking=booking, phone=phone, amount=amount,
        merchant_request_id=data.get('MerchantRequestID', ''),
        checkout_request_id=data['CheckoutRequestID'],
    )
    return JsonResponse({
        'payment_id': payment.pk,
        'status_url': reverse('bookings:payment_status', args=[payment.pk]),
        'message': 'Check your phone and enter your M-Pesa PIN.',
    })


@login_required
def payment_status(request, payment_id):
    payment = get_object_or_404(Payment, pk=payment_id, booking__user=request.user)

    # Only ask Daraja while the payment is still pending, and not in the first 5 seconds.
    if payment.status == 'pending' and timezone.now() - payment.created_at > timedelta(seconds=5):
        code, desc = mpesa.stk_query(payment.checkout_request_id)
        if code is not None:
            with transaction.atomic():
                p = Payment.objects.select_for_update().get(pk=payment.pk)
                if p.status == 'pending':          # idempotent: only settle once
                    p.result_code = code
                    p.result_desc = desc[:255]
                    if code == 0:
                        p.status = 'success'
                    elif code == 1032:
                        p.status = 'cancelled'
                    else:
                        p.status = 'failed'
                    p.save()

                    if p.status == 'success':
                        b = p.booking
                        if b.status == 'cancelled':
                            p.result_desc = 'Paid on a cancelled booking: needs refund.'
                            p.save(update_fields=['result_desc'])
                        elif b.is_fully_paid:
                            b.status = 'paid'
                            b.is_confirmed = True
                            b.save(update_fields=['status', 'is_confirmed'])
                payment = p

    return JsonResponse({
        'status': payment.status,
        'message': payment.result_desc,
        'receipt': payment.receipt_number or '',
    })


# from django.contrib import messages
# from django.shortcuts import get_object_or_404, redirect, render
# from .forms import BookingForm, ContactForm
# from django.contrib.auth import login
# from django.contrib.auth.decorators import login_required

# from .forms import BookingForm, ContactForm, RegisterForm
# from .models import Booking, Package
# from django.utils import timezone


# def home(request):
#     return render(request, 'bookings/index.html')

# def about(request):
#     return render(request, 'bookings/about.html')

# def services(request):
#     return render(request, 'bookings/services.html')

# def packages(request):
#     return render(request, 'bookings/packages.html',
#                   {'packages': Package.objects.filter(is_active=True)})

# def blog(request):
#     return render(request, 'bookings/blog.html')

# def destination(request):
#     return render(request, 'bookings/destination.html')

# def tour(request):
#     return render(request, 'bookings/tour.html')

# def booking(request):
#     if request.method == 'POST':
#         form = BookingForm(request.POST)
#         if form.is_valid():
#             booking = form.save(commit=False)
#             if request.user.is_authenticated:
#                 booking.user = request.user
#             booking.save()
#             messages.success(request, 'Thank you! Your booking request has been received.')
#             return redirect('bookings:booking')
#     else:
#         form = BookingForm(initial={'package': request.GET.get('package')})
#     return render(request, 'bookings/booking.html', {'form': form})

# def gallery(request):
#     return render(request, 'bookings/gallery.html')

# def guides(request):
#     return render(request, 'bookings/guides.html')

# def testimonial(request):
#     return render(request, 'bookings/testimonial.html')

# def contact(request):
#     if request.method == 'POST':
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Message sent. We will reply shortly.')
#             return redirect('bookings:contact')
#     else:
#         form = ContactForm()
#     return render(request, 'bookings/contact.html', {'form': form})

# def register(request):
#     if request.method == 'POST':
#         form = RegisterForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             messages.success(request, 'Welcome! Your account has been created.')
#             return redirect('bookings:dashboard')
#     else:
#         form = RegisterForm()
#     return render(request, 'bookings/register.html', {'form': form})


# @login_required
# def dashboard(request):
#     my_bookings = Booking.objects.filter(user=request.user)
#     today = timezone.localdate()
#     context = {
#         'bookings': my_bookings,
#         'total': my_bookings.count(),
#         'confirmed': my_bookings.filter(status__in=['awaiting_payment', 'paid']).count(),
#         'pending': my_bookings.filter(status='pending').count(),
#         'next_trip': my_bookings.filter(travel_date__gte=today).order_by('travel_date').first(),
#     }
#     return render(request, 'bookings/dashboard.html', context)

# @login_required
# def pay(request, booking_id):
#     booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
#     if booking.status != 'awaiting_payment' or not booking.amount_due:
#         messages.error(request, 'This booking is not ready for payment yet.')
#         return redirect('bookings:dashboard')
#     return render(request, 'bookings/pay.html', {'booking': booking})

# # Create your views here.
