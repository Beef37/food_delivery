from django import forms
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Order
from .services import calculate_order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['address', 'distance', 'delivery_type']

def home(request):
    form = OrderForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        order = form.save()
        if calculate_order(order):
            messages.success(request, f'Заказ №{order.pk}: доставка {order.price} ₽')
        else:
            messages.error(request, f'Заказ №{order.pk} сохранён. Расчёт временно недоступен.')
        return redirect('home')
    return render(request, 'orders/home.html', {'form': form})
