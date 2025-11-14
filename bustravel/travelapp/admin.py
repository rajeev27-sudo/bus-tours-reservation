from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Registration)
admin.site.register(Login)
admin.site.register(Location)
admin.site.register(BusTourPackage)
admin.site.register(Booking)