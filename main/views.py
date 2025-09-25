
import time
import hashlib
from django.shortcuts import render, redirect, get_object_or_404
from .models import Registration  # если есть такая модель
from .forms import RegistrationForm  # если создавал форму
from django.http import HttpResponse
from django.conf import settings
import os
from datetime import date
from main import views






def index(request):
  return render(request, 'main/index.html')


def about(request):
  return render(request, 'main/about.html')

def register_view(request):
    if request.method == 'POST':
        # пример получения данных
        name = request.POST.get('name')
        email = request.POST.get('email')

        # сохранить в базу данных
        registration = Registration.objects.create(name=name, email=email)

        # перенаправление на страницу оплаты
        return redirect('payment_page', registration_id=registration.id)

    return render(request, 'register.html')

def fotosession_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save()
            # Перенаправление на страницу с выбором способа оплаты
            return redirect('payment_choice', registration_id=registration.id)
    else:
        form = RegistrationForm()
    return render(request, 'main/fotosession.html', {'form': form})

# # Страница выбора способа оплаты

def payment_choice_view(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)  # Получаем регистрацию по ID

    return render(request, 'main/payment_choice.html', {'registration': registration})
# def payment_choice_view(request, registration_id):
#     registration = Registration.objects.get(id=registration_id)

#     if request.method == 'POST':
#         if 'pay_now' in request.POST:
#             registration.payment_option = 'now'
#             registration.save()
#             return redirect('payment_page', registration_id=registration.id)

#         elif 'pay_later' in request.POST:
#             registration.payment_option = 'later'
#             registration.save()
#             return redirect('waiting_page')

#     return render(request, 'main/payment_choice.html', {'registration': registration})

# Страница оплаты
def payment_page_view(request, registration_id):
    registration = Registration.objects.get(id=registration_id)

    order_date = str(int(time.time()))
    order_reference = f"order_{registration.id}"
    amount = "100"
    currency = 'PLN'

    merchant_account = settings.WAYFORPAY_MERCHANT_ACCOUNT
    merchant_domain_name = settings.WAYFORPAY_MERCHANT_DOMAIN_NAME
    secret_key = settings.WAYFORPAY_SECRET_KEY

    # Генерация подписи
    signature_str = f"{merchant_account};{merchant_domain_name};{order_reference};{amount};{currency};{order_date};{secret_key}"
    merchant_signature = hashlib.md5(signature_str.encode('utf-8')).hexdigest().upper()

    context = {
        'registration': registration,
        'merchant_account': merchant_account,
        'merchant_domain_name': merchant_domain_name,
        'merchant_signature': merchant_signature,
        'order_reference': order_reference,
        'order_date': order_date,
        'amount': amount,
        'currency': currency,
        'client_first_name': registration.client_first_name,
        'client_last_name': registration.client_last_name,
        'client_email': registration.client_email,
        'client_phone': registration.client_phone,
    }

    return render(request, 'main/payment_page.html', context)

# Страница ожидания
def waiting_page_view(request):
    return render(request, 'main/waiting_page.html')

def your_view(request):
    return render(request, 'your_template.html', {today: date.today().isoformat()})



# def event_view(request):
#     if request.method == 'POST':
#         form = RegistrationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return render(request, 'main/succes.html')  # Перенаправление на страницу оплаты
#     else:
#         form = RegistrationForm()
#     return render(request, 'main/event.html', {'form': form})

# def payment(request):
#    return render(request, 'main/payment.html')