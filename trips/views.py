from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignupForm
from django.contrib.auth.decorators import login_required
from .forms import TripForm
from .models import Trip
from django.shortcuts import get_object_or_404
import requests

def home(request):
    return render(request, 'home.html')

def signup_view(request):
    form = SignupForm()

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')

    return render(request, 'signup.html', {'form': form})

def login_view(request):
    form = AuthenticationForm()

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')

    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('/')
@login_required
def add_trip(request):

    form = TripForm()

    if request.method == 'POST':
        form = TripForm(request.POST, request.FILES)

        if form.is_valid():
            trip = form.save(commit=False)
            trip.user = request.user
            trip.save()

            return redirect('/')

    return render(request, 'add_trip.html', {'form': form})
@login_required
def trip_list(request):

    query = request.GET.get('q')

    trips = Trip.objects.filter(user=request.user)

    if query:
        trips = trips.filter(destination__icontains=query)

    return render(request, 'trip_list.html', {
        'trips': trips,
        'query': query
    })
@login_required
def edit_trip(request, trip_id):

    trip = get_object_or_404(Trip, id=trip_id, user=request.user)

    form = TripForm(instance=trip)

    if request.method == 'POST':
        form = TripForm(request.POST, request.FILES, instance=trip)

        if form.is_valid():
            form.save()
            return redirect('/my-trips')

    return render(request, 'edit_trip.html', {'form': form})
@login_required
def delete_trip(request, trip_id):

    trip = get_object_or_404(Trip, id=trip_id, user=request.user)

    trip.delete()

    return redirect('/my-trips')
@login_required
def weather_view(request):

    weather_data = None
    error = None

    if request.method == 'POST':

        city = request.POST.get('city')

        api_key = 'f65da2fbdba33bea85e72d2b2fee82e8'

        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

        response = requests.get(url)

        data = response.json()

        if response.status_code == 200:

            weather_data = {
                'city': city,
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon']
            }

        else:
            error = data.get('message', 'City not found')

    return render(request, 'weather.html', {
        'weather': weather_data,
        'error': error
    })