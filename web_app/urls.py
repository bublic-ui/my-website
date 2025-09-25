"""
URL configuration for web_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from main import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include('main.urls')),  # Здесь мы подключаем основной файл urls.py
    path('register/', views.fotosession_view, name='registration'),  # Заменить на event_view, если хотите использовать эту функцию
    path('payment_choice/<int:registration_id>/', views.payment_choice_view, name='payment_choice'),
    path('payment/<int:registration_id>/', views.payment_page_view, name='payment'),
    path('waiting/', views.waiting_page_view, name='waiting_page'),
]
