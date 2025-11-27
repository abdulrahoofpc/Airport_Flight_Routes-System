# routes/admin.py
from django.contrib import admin
from .models import Airport, Route

@admin.register(Airport)
class AirportAdmin(admin.ModelAdmin):
    list_display = ['code', 'name']
    search_fields = ['code', 'name']

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ['airport', 'position', 'duration', 'distance']
    list_filter = ['position']
    search_fields = ['airport__code', 'airport__name']