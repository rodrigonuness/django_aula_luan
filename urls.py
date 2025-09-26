from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'nominatim_app/home.html')

def about(request):
    return render(request, 'nominatim_app/about.html')