import base64
from datetime import datetime

import requests
from django.conf import settings


class MpesaError(Exception):
    pass


def base_url():
    if getattr(settings, 'MPESA_ENVIRONMENT', 'sandbox') == 'production':
        return 'https://api.safaricom.co.ke'
    return 'https://sandbox.safaricom.co.ke'


def normalize_phone(raw):
    p = (raw or '').strip().replace('+', '').replace(' ', '').replace('-', '')
    if p.startswith('0'):
        p = '254' + p[1:]
    if not (p.startswith('254') and len(p) == 12 and p.isdigit()):
        raise ValueError('Enter a valid Safaricom number, e.g. 0712345678.')
    return p


def get_token():
    try:
        r = requests.get(
            f'{base_url()}/oauth/v1/generate?grant_type=client_credentials',
            auth=(settings.MPESA_CONSUMER_KEY, settings.MPESA_CONSUMER_SECRET),
            timeout=30,
        )
        r.raise_for_status()
        return r.json()['access_token']
    except (requests.RequestException, KeyError, ValueError):
        raise MpesaError('Could not authenticate with M-Pesa.')


def _password():
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    raw = f'{settings.MPESA_EXPRESS_SHORTCODE}{settings.MPESA_PASSKEY}{timestamp}'
    return timestamp, base64.b64encode(raw.encode()).decode()


def stk_push(phone, amount, reference, description='Safiri Tours'):
    timestamp, password = _password()
    payload = {
        'BusinessShortCode': settings.MPESA_EXPRESS_SHORTCODE,
        'Password': password,
        'Timestamp': timestamp,
        'TransactionType': 'CustomerPayBillOnline',
        'Amount': int(amount),
        'PartyA': phone,
        'PartyB': settings.MPESA_EXPRESS_SHORTCODE,
        'PhoneNumber': phone,
        # Not used yet: we check the result with stk_query instead of waiting for this.
        'CallBackURL': getattr(settings, 'MPESA_CALLBACK_URL', 'https://example.com/callback/'),
        'AccountReference': reference[:12],
        'TransactionDesc': description[:13],
    }
    try:
        r = requests.post(
            f'{base_url()}/mpesa/stkpush/v1/processrequest',
            json=payload,
            headers={'Authorization': f'Bearer {get_token()}'},
            timeout=30,
        )
        data = r.json()
    except (requests.RequestException, ValueError):
        raise MpesaError('M-Pesa is not responding. Please try again.')
    if data.get('ResponseCode') != '0':
        raise MpesaError(data.get('errorMessage') or data.get('ResponseDescription') or 'STK push failed.')
    return data


def stk_query(checkout_request_id):
    """Returns the integer ResultCode, or None if the transaction is still being processed."""
    timestamp, password = _password()
    try:
        r = requests.post(
            f'{base_url()}/mpesa/stkpushquery/v1/query',
            json={
                'BusinessShortCode': settings.MPESA_EXPRESS_SHORTCODE,
                'Password': password,
                'Timestamp': timestamp,
                'CheckoutRequestID': checkout_request_id,
            },
            headers={'Authorization': f'Bearer {get_token()}'},
            timeout=30,
        )
        data = r.json()
    except (requests.RequestException, ValueError):
        return None, 'Could not reach M-Pesa.'
    if 'ResultCode' in data:
        return int(data['ResultCode']), str(data.get('ResultDesc', ''))
    return None, ''   # errorCode "being processed" or similar: try again later