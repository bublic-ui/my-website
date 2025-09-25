from django.contrib import admin
from .models import Client, ClientEvent

class ClientEventInline(admin.TabularInline):
    model = ClientEvent
    extra = 0

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'status', 'registered_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('status',)
    inlines = [ClientEventInline]