from django.db import models
import datetime
from django.core.validators import MaxValueValidator, MinValueValidator
from decimal import Decimal
# Create your models here.
class Registration(models.Model):
    fname=models.TextField(max_length=100)
    email=models.EmailField()
    username=models.CharField(max_length=100)
    pass1=models.CharField(max_length=100)
    pass2=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    def __str__(self):
        return f"{self.fname}"

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
class Location(models.Model):
    name = models.CharField(max_length=255, help_text="City or place name")
    country = models.CharField(max_length=100, help_text="Country name")

    def __str__(self):
        return f"{self.name}, {self.country}"
class BusTourPackage(models.Model):
    # Basic details about the package
    name = models.CharField(max_length=255, help_text="Name of the tour package")
    description = models.TextField(help_text="Detailed description of the tour")
    
    # From and To Places
    from_place = models.ForeignKey(Location, related_name='starting_tours', on_delete=models.CASCADE, help_text="Starting location")
    to_place = models.ForeignKey(Location, related_name='destination_tours', on_delete=models.CASCADE, help_text="Destination location")
    
    # Duration and scheduling
    duration_days = models.IntegerField(help_text="Number of days for the tour")
    start_date = models.DateField(help_text="Tour start date")
    end_date = models.DateField(help_text="Tour end date")

    # Pricing details
    price_per_person = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price per person")
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00, help_text="Discount on the package price")

    # Additional optional fields
    included_activities = models.TextField(blank=True, help_text="List of activities included in the package")
    transportation_type = models.CharField(max_length=100, choices=[
        ('bus', 'Bus'),
        ('minivan', 'Minivan'),
        ('suv', 'SUV'),
    ], default='bus', help_text="Type of transportation for the tour")
    seat = models.IntegerField(help_text="Maximum number of participants")
    booking_deadline = models.DateField(help_text="Deadline to book the tour")
    availability_status = models.BooleanField(default=True, help_text="Is the package currently available?")

    def __str__(self):
        return f"{self.name}: {self.from_place} to {self.to_place} ({self.start_date} to {self.end_date})"

    class Meta:
        ordering = ['start_date']
        verbose_name = "Bus Tour Package"
        verbose_name_plural = "Bus Tour Packages"


class Booking(models.Model):
    user = models.ForeignKey(Registration, on_delete=models.CASCADE, help_text="User making the booking")
    package = models.ForeignKey(BusTourPackage, on_delete=models.CASCADE, help_text="Tour package being booked")
    booking_date = models.DateField(default=datetime.date.today, help_text="Date when the booking is made")
    #travel_date = models.DateField(help_text="Date when the user plans to start the tour")
    num_people = models.PositiveIntegerField(validators=[MinValueValidator(1)], help_text="Number of people included in the booking")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Total cost for the booking")

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending', help_text="Current status of the booking")

    def save(self, *args, **kwargs):
        # Calculate total price based on the number of people and price per person from the package
        self.total_price =Decimal( self.num_people) * Decimal(self.package.price_per_person)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking for {self.user.username} - {self.package.name} "
