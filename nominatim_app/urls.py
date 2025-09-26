from django.urls import path
from .views import nominatim_search

urlpatterns = [
    path('', nominatim_search, name='nominatim_search'),
]
