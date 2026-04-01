import requests
import datetime
from django.shortcuts import render

def home(request):
    city = 'indore'
    if request.method == 'POST':
        city = request.POST.get('city', 'indore')

    api_key = 'fd1955ef125555f6de5ee2f0ff00f11d'
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': api_key, 'units': 'metric'}

    try:
        response = requests.get(url, params=params)
        data = response.json()

        # Check if the city was found (status code 200)
        if data.get('cod') == 200:
            context = {
                'city': city,
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon'],
                'temp': round(data['main']['temp']),
                'day': datetime.date.today(),
                'error': False # No error
            }
        else:
            # City not found or other API error
            context = {
                'city': city,
                'error': True,
                'message': f"City '{city}' not found. Please try again.",
                'day': datetime.date.today(),
            }
            
    except Exception:
        context = {
            'error': True,
            'message': "Connection error. Please check your internet.",
            'day': datetime.date.today(),
        }

    return render(request, "index.html", context)