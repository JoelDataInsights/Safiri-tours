from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from . import mpesa
from .models import Payment


def settle_payment(checkout_request_id, code, desc, receipt=None, amount=None, raw=None):
    """Apply an M-Pesa result once. Safe to call repeatedly."""
    with transaction.atomic():
        p = (Payment.objects.select_for_update().select_related('booking')
             .get(checkout_request_id=checkout_request_id))
        if p.status != 'pending':
            return p
        p.result_code = code
        p.result_desc = (desc or '')[:255]
        if raw is not None:
            p.raw_callback = raw
        if receipt:
            p.receipt_number = receipt
        p.status = 'success' if code == 0 else 'cancelled' if code == 1032 else 'failed'
        mismatch = code == 0 and amount is not None and int(float(amount)) != p.amount
        if mismatch:
            p.result_desc = f'Amount mismatch: paid {amount}, expected {p.amount}. Needs review.'
        p.save()
        if p.status == 'success' and not mismatch:
            b = p.booking
            if b.status == 'cancelled':
                p.result_desc = 'Paid on a cancelled booking: needs refund.'
                p.save(update_fields=['result_desc'])
            elif b.is_fully_paid:
                b.status = 'paid'
                b.is_confirmed = True
                b.save(update_fields=['status', 'is_confirmed'])
        return p


def start_mpesa_payment(booking, raw_phone):
    """Returns (payload, http_status). The amount comes from the database."""
    if booking.status != 'awaiting_payment' or booking.balance <= 0:
        return {'error': 'This booking is not ready for payment.'}, 400
    recent = timezone.now() - timedelta(minutes=2)
    if booking.payments.filter(status='pending', created_at__gte=recent).exists():
        return {'error': 'A payment prompt was just sent. Check your phone.'}, 429
    try:
        phone = mpesa.normalize_phone(raw_phone)
    except ValueError as e:
        return {'error': str(e)}, 400
    amount = booking.balance
    try:
        data = mpesa.stk_push(phone, amount, f'SAFIRI{booking.pk}')
    except mpesa.MpesaError as e:
        return {'error': str(e)}, 502
    payment = Payment.objects.create(
        booking=booking, phone=phone, amount=amount,
        merchant_request_id=data.get('MerchantRequestID', ''),
        checkout_request_id=data['CheckoutRequestID'],
    )
    return {'payment_id': payment.pk,
            'message': 'Check your phone and enter your M-Pesa PIN.'}, 200