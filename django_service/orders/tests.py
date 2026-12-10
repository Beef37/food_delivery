from unittest.mock import patch, Mock
from decimal import Decimal
import requests
from django.test import TestCase
from .models import Order, DeliveryType
from .services import calculate_order

class CalculationTests(TestCase):
    def setUp(self):
        self.order = Order.objects.create(address='Тест', distance=10, delivery_type=DeliveryType.objects.get(code='car'))
    @patch('orders.services.requests.post')
    def test_success(self, post):
        post.return_value = Mock(json=lambda: {'price':'400.00','currency':'RUB'})
        self.assertTrue(calculate_order(self.order))
        self.order.refresh_from_db()
        self.assertEqual(self.order.price, Decimal('400.00'))
        self.assertEqual(self.order.status, 'calculated')
    @patch('orders.services.requests.post', side_effect=requests.Timeout)
    def test_timeout(self, post):
        self.assertFalse(calculate_order(self.order))
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'error')
        self.assertIsNone(self.order.price)
