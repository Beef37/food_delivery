from decimal import Decimal, InvalidOperation
import requests
from django.conf import settings
from .models import Order

def calculate_order(order):
    order.price = None
    try:
        response = requests.post(settings.CALCULATOR_URL, json={'distance': str(order.distance), 'delivery_type': order.delivery_type.code}, timeout=(2, 3))
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, dict) or data.get('currency') != 'RUB':
            raise ValueError('Invalid response')
        price = Decimal(str(data['price']))
        if not price.is_finite() or not 0 <= price <= Decimal('99999999.99') or price != price.quantize(Decimal('0.01')):
            raise ValueError('Invalid price')
        order.price = price
        order.status = Order.Status.CALCULATED
    except (requests.RequestException, ValueError, KeyError, InvalidOperation):
        order.status = Order.Status.ERROR
    order.save(update_fields=['price', 'status'])
    return order.status == Order.Status.CALCULATED
