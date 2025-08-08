from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'location', 'description')
    list_filter = ('date', 'location')
    search_fields = ('name', 'location', 'description')
    date_hierarchy = 'date'
    ordering = ('date',)
