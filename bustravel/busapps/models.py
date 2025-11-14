from django.db import models # type: ignore

# Create your models here.
'''class Registration(models.Model):
    fname=models.TextField(max_length=100)
    email=models.EmailField()
    username=models.CharField(max_length=100)
    pass1=models.CharField(max_length=100)
    pass2=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Location(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
# class BusPackage(models.Model):
#     name = models.CharField(max_length=100)  # e.g., "Super Deluxe", "Luxury Sleeper"
#     price = models.DecimalField(max_digits=10, decimal_places=2)  # Price of the package
#     timing = models.CharField(max_length=50)  # e.g., "10:00 AM - 06:00 PM"
#     from_location = models.ForeignKey(Location, related_name='departures', on_delete=models.CASCADE)
#     to_location = models.ForeignKey(Location, related_name='arrivals', on_delete=models.CASCADE)
    
#     def __str__(self):
#         return f"{self.name} ({self.from_location} to {self.to_location})"

class Booking(models.Model):
    bus_name = models.CharField(max_length=255, default='')
    from_location = models.CharField(max_length=50)
    to_location = models.CharField(max_length=50)
    date_in = models.DateField()
    bus_type = models.CharField(max_length=255, default='')
    seat_list = models.CharField(max_length=255, default='')
    price = models.CharField(max_length=255, default='')
    time = models.CharField(max_length=255, default='')
    selected_seats = models.CharField(max_length=255, default='')
    return_date = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.bus_name


class BookedPackage(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, default='', null=True)
    username = models.ForeignKey(Registration, on_delete=models.CASCADE)  # To track which user made the booking
    booked_on = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    selected_seats = models.CharField(max_length=255)  # To store selected seats at the time of booking
    status = models.CharField(max_length=50, default='Confirmed')  # Status field to track the booking status

    def __str__(self):
        # Format as a string to avoid returning datetime directly
        return f"Booked Package: {self.booking.bus_name} on {self.booked_on.strftime('%Y-%m-%d %H:%M:%S')}"


'''
