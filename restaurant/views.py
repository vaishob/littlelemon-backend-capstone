# from django.http import HttpResponse
from django.shortcuts import render
from .forms import BookingForm
from .models import Menu
from django.core import serializers
from .models import Booking
from datetime import datetime
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import redirect


# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def reservations(request):
    date = request.GET.get('date',datetime.today().date())
    bookings = Booking.objects.all()
    booking_json = serializers.serialize('json', bookings)
    return render(request, 'bookings.html',{"bookings":booking_json})

def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {'form':form}
    return render(request, 'book.html', context)

# Add your code here to create new views
def menu(request):
    menu_data = Menu.objects.all()
    main_data = {"menu": menu_data}
    return render(request, 'menu.html', {"menu": main_data})


def display_menu_item(request, pk=None): 
    if pk: 
        menu_item = Menu.objects.get(pk=pk) 
    else: 
        menu_item = "" 
    return render(request, 'menu_item.html', {"menu_item": menu_item}) 

# -----------------------------------------------------------------------------
# API VIEWS
#
# The following view functions expose JSON endpoints for the menu and
# bookings. These APIs allow clients to retrieve menu data and create or
# query reservations via simple HTTP requests. They leverage Django's
# serializers to convert querysets to JSON and enforce duplicate booking
# checks to prevent conflicts.

def api_menu(request):
    """
    Return all menu items as a JSON array.  Only GET requests are supported.

    This endpoint serializes the entire Menu queryset to JSON and returns it
    as an application/json response.  It does not perform pagination or
    authentication and is intended for demonstration purposes.
    """
    menu_items = Menu.objects.all()
    menu_json = serializers.serialize('json', menu_items)
    return HttpResponse(menu_json, content_type='application/json')


@csrf_exempt
def api_bookings(request):
    """
    Handle booking creation and retrieval via an API.

    * **POST** — Accepts a JSON payload with `first_name`, `reservation_date`
      and `reservation_slot`.  If the specified date/slot combination is
      free, a new Booking is created.  Otherwise an error response is
      returned.
    * **GET** — Returns a list of bookings for a given date (query parameter
      `date`).  If no date is provided the current date is used.  The
      response is a JSON array of booking objects.
    """
    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return HttpResponse("{'error':1}", content_type='application/json')
        # Ensure required keys are present
        if not all(key in data for key in ('first_name', 'reservation_date', 'reservation_slot')):
            return HttpResponse("{'error':1}", content_type='application/json')
        # Check for existing booking
        exists = Booking.objects.filter(
            reservation_date=data['reservation_date'],
            reservation_slot=data['reservation_slot']
        ).exists()
        if not exists:
            booking = Booking(
                first_name=data['first_name'],
                reservation_date=data['reservation_date'],
                reservation_slot=data['reservation_slot'],
            )
            booking.save()
        else:
            return HttpResponse("{'error':1}", content_type='application/json')
    # GET or after POST: return bookings for a given date
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.filter(reservation_date=date)
    booking_json = serializers.serialize('json', bookings)
    return HttpResponse(booking_json, content_type='application/json')


# -----------------------------------------------------------------------------
# AUTHENTICATION VIEWS
#
# Registration is handled via Django's built-in UserCreationForm.  Upon
# successful registration the user is automatically logged in and redirected
# to the home page.

def register(request):
    """
    Display a registration form and create a new user when submitted.

    This view wraps Django's UserCreationForm.  On successful form
    submission the new user is saved, logged in and redirected to the home
    page.  On GET requests the blank form is rendered.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

@csrf_exempt
def bookings(request):
    """
    API endpoint for handling bookings and retrieving available slots.

    This view performs two distinct functions depending on the HTTP
    method:

    * **POST** — Accepts JSON data containing a first name,
      reservation date and reservation slot.  If a booking for the
      given date and time does not already exist, a new Booking
      instance is saved.  If a conflicting booking exists the view
      returns a JSON error response.
    * **GET** — Retrieves all bookings for a requested date (or today
      when no date parameter is supplied) and returns them as a JSON
      serialisation.
    """
    # Handle new booking submissions
    if request.method == "POST":
        # Parse the JSON body of the request into a Python dict
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return HttpResponse("{'error':1}", content_type='application/json')
        # Check whether a booking already exists for the selected date and slot
        exist = Booking.objects.filter(
            reservation_date=data['reservation_date']
        ).filter(
            reservation_slot=data['reservation_slot']
        ).exists()
        # If there is no existing booking we create one
        if not exist:
            booking = Booking(
                first_name=data['first_name'],
                reservation_date=data['reservation_date'],
                reservation_slot=data['reservation_slot'],
            )
            booking.save()
        else:
            return HttpResponse("{'error':1}", content_type='application/json')
    # Handle retrieval of bookings for a specific date
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.all().filter(reservation_date=date)
    booking_json = serializers.serialize('json', bookings)
    return HttpResponse(booking_json, content_type='application/json')
