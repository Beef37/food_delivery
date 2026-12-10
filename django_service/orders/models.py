from decimal import Decimal
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class DeliveryType(models.Model):
    code = models.SlugField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Order(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'Новый'
        CALCULATED = 'calculated', 'Рассчитан'
        ERROR = 'error', 'Ошибка расчёта'
    address = models.CharField('Адрес', max_length=255)
    distance = models.DecimalField('Расстояние, км', max_digits=7, decimal_places=2, validators=[MinValueValidator(Decimal('0.01')), MaxValueValidator(Decimal('1000'))])
    delivery_type = models.ForeignKey(DeliveryType, on_delete=models.PROTECT, verbose_name='Тип доставки')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Заказ №{self.pk}'
