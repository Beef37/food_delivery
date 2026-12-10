from django.db import migrations

def seed(apps, schema_editor):
    model = apps.get_model('orders', 'DeliveryType')
    for code, name in [('walking','Пеший'),('car','Авто'),('express','Экспресс')]:
        model.objects.get_or_create(code=code, defaults={'name':name})

class Migration(migrations.Migration):
    dependencies = [('orders','0001_initial')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
