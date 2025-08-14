# rental/models.py
from django.db import models
from django.contrib.auth.models import User
import datetime

class Car(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='car_images/')
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2)
    km_driven = models.IntegerField()
    seats = models.IntegerField()
    FUEL_CHOICES = (
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('Electric', 'Electric'),
    )
    fuel_type = models.CharField(max_length=10, choices=FUEL_CHOICES)
    available = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0) 
    
    def __str__(self):
        return self.name

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    duration_hours = models.DecimalField(max_digits=5, decimal_places=2)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    booking_date = models.DateTimeField(auto_now_add=True)
    rental_date = models.DateField(default=datetime.date.today)
    
    def __str__(self):
        return f"Booking {self.id} by {self.user.username}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    driving_license = models.FileField(upload_to='licenses/')
    
    def __str__(self):
        return self.user.username
