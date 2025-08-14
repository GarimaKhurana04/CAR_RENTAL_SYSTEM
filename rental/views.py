# rental/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Car, Booking, UserProfile
from django.contrib import messages
from decimal import Decimal

def home(request):
    return render(request, 'home.html')

@login_required(login_url='login')
def booking(request):
    # Start with available cars
    cars = Car.objects.filter(available=True)
    
    # Get filter parameters from GET request
    price_low = request.GET.get('price_low')
    price_high = request.GET.get('price_high')
    km_driven = request.GET.get('km_driven')
    seats = request.GET.get('seats')
    fuel = request.GET.get('fuel')
    min_rating = request.GET.get('rating')
    
    # Apply filters if provided
    if price_low:
        try:
            price_low = float(price_low)
            cars = cars.filter(price_per_hour__gte=price_low)
        except ValueError:
            pass
    if price_high:
        try:
            price_high = float(price_high)
            cars = cars.filter(price_per_hour__lte=price_high)
        except ValueError:
            pass
    if km_driven:
        try:
            km_driven = int(km_driven)
            cars = cars.filter(km_driven__lte=km_driven)
        except ValueError:
            pass
    if seats:
        try:
            seats = int(seats)
            cars = cars.filter(seats=seats)
        except ValueError:
            pass
    if fuel:
        cars = cars.filter(fuel_type=fuel)
    if min_rating:
        try:
            min_rating = float(min_rating)
            cars = cars.filter(rating__gte=min_rating)
        except ValueError:
            pass

    context = {'cars': cars}
    return render(request, 'booking.html', context)

@login_required(login_url='login')
def book_car(request, car_id):
    car = get_object_or_404(Car, id=car_id, available=True)
    if request.method == 'POST':
        # Get duration and date from POST data
        duration = Decimal(request.POST.get('duration'))
        rental_date = request.POST.get('date')  # Expecting format YYYY-MM-DD
        tax_rate = Decimal('0.10')  # 10% tax
        base_cost = car.price_per_hour * duration
        total_cost = base_cost + (base_cost * tax_rate)
        
        # Create the booking
        booking = Booking.objects.create(
            user=request.user,
            car=car,
            duration_hours=duration,
            total_cost=total_cost,
            rental_date=rental_date
        )
        # Mark the car as unavailable
        car.available = False
        car.save()
        return redirect('booking_confirmation', booking_id=booking.id)
    else:
        return render(request, 'book_car.html', {'car': car})

@login_required(login_url='login')
def booking_confirmation(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'booking_confirmation.html', {'booking': booking})

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        email = request.POST['email']
        address = request.POST['address']
        phone_number = request.POST['phone_number']
        driving_license = request.FILES.get('driving_license')
        
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')
        if not driving_license:
            messages.error(request, "Driving license is required")
            return redirect('register')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(
            user=user,
            address=address,
            phone_number=phone_number,
            driving_license=driving_license
        )
        login(request, user)
        return redirect('home')
    return render(request, 'register.html')

@login_required(login_url='login')
def rate_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    if request.method == 'POST':
        try:
            rating = float(request.POST.get('rating'))
            # For simplicity, update the rating directly.
            # In a production system, you might calculate an average of multiple ratings.
            car.rating = rating
            car.save()
        except (ValueError, TypeError):
            # Handle invalid input if necessary.
            pass
    return redirect('booking')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
