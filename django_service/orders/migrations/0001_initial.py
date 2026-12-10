from decimal import Decimal
from django.db import migrations, models
import django.db.models.deletion
import django.core.validators

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='DeliveryType', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('code', models.SlugField(unique=True)), ('name', models.CharField(max_length=100))]),
        migrations.CreateModel(name='Order', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('address', models.CharField(max_length=255, verbose_name='Адрес')), ('distance', models.DecimalField(decimal_places=2, max_digits=7, validators=[django.core.validators.MinValueValidator(Decimal('0.01')), django.core.validators.MaxValueValidator(Decimal('1000'))], verbose_name='Расстояние, км')), ('status', models.CharField(choices=[('new','Новый'),('calculated','Рассчитан'),('error','Ошибка расчёта')], default='new', max_length=20)), ('price', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True)), ('created_at', models.DateTimeField(auto_now_add=True)), ('delivery_type', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='orders.deliverytype', verbose_name='Тип доставки'))])]
