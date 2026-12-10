from django.contrib import admin, messages
from .models import DeliveryType, Order
from .services import calculate_order

admin.site.register(DeliveryType)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'address', 'distance', 'delivery_type', 'price', 'status', 'created_at')
    list_filter = ('status', 'delivery_type')
    readonly_fields = ('price', 'status', 'created_at')
    actions = ['recalculate']
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if not change or {'distance', 'delivery_type'}.intersection(form.changed_data):
            if not calculate_order(obj):
                self.message_user(request, 'Заказ сохранён, но расчёт недоступен.', messages.WARNING)
    @admin.action(description='Повторить расчёт')
    def recalculate(self, request, queryset):
        count = sum(calculate_order(order) for order in queryset)
        self.message_user(request, f'Успешно рассчитано: {count} из {queryset.count()}')
