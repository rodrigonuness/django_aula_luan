from django.contrib import admin
from .models import Nominatim

@admin.register(Nominatim)
class NominatimAdmin(admin.ModelAdmin):
    list_display = ('address', 'latitude', 'longitude', 'created_at')