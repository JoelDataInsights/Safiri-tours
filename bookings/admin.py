from django.contrib import admin

from .models import Booking, ContactMessage, Package, Payment


@admin.action(description='Confirm and request payment')
def confirm_for_payment(modeladmin, request, queryset):
    ready = queryset.filter(status='pending', amount_due__gt=0)
    count = ready.update(status='awaiting_payment', is_confirmed=True)
    skipped = queryset.count() - count
    msg = f'{count} booking(s) moved to awaiting payment.'
    if skipped:
        msg += f' {skipped} skipped (not pending, or amount due is 0).'
    modeladmin.message_user(request, msg)


class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 0
    can_delete = False
    fields = ('provider', 'phone', 'amount', 'status', 'receipt_number', 'created_at')
    readonly_fields = fields

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'package', 'travel_date', 'persons', 'user',
                    'status', 'amount_due', 'is_confirmed', 'created_at')
    list_filter = ('status', 'is_confirmed', 'travel_date')
    list_editable = ('status', 'amount_due')
    search_fields = ('name', 'email', 'destination')
    actions = [confirm_for_payment]
    inlines = [PaymentInline]

    def save_model(self, request, obj, form, change):
        # Keep is_confirmed in sync with status so the two fields cannot drift.
        obj.is_confirmed = obj.status in ('awaiting_payment', 'paid')
        super().save_model(request, obj, form, change)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject')


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('title','category', 'location', 'price', 'days', 'is_active')
    list_filter = ('is_active', 'category')
    search_fields = ('title', 'location')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'booking', 'provider', 'phone', 'amount', 'status',
                    'receipt_number', 'created_at')
    list_filter = ('status', 'provider')
    search_fields = ('receipt_number', 'phone', 'checkout_request_id')
    readonly_fields = [f.name for f in Payment._meta.fields]  # audit log: view only

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False