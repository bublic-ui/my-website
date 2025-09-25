
from django.urls import path
from main import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('fotosession/', views.fotosession_view, name='fotosession'),  # Ссылка на событие (регистрацию)
    path('payment_choice/<int:registration_id>/', views.payment_choice_view, name='payment_choice'),
    path('payment/<int:registration_id>/', views.payment_page_view, name='payment'),
    path('waiting_page/', views.waiting_page_view, name='waiting_page'),
]