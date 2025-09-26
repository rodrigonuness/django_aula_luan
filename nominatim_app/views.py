from django.shortcuts import render
import requests

def nominatim_search(request):
    query = request.GET.get('address', '')
    result = None
    if query:
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            'q': query,
            'format': 'json',
            'addressdetails': 1,
            'limit': 1,
        }
        headers = {'User-Agent': 'django-nominatim-app'}
        response = requests.get(url, params=params, headers=headers)
        data = response.json()
        if data:
            result = {
                'lat': data[0]['lat'],
                'lon': data[0]['lon'],
                'display_name': data[0]['display_name'],
            }
    return render(request, 'nominatim_app/search.html', {'result': result, 'query': query})
