# from django.shortcuts import redirect, render, get_object_or_404 # type: ignore
# #from .models import Registration
# from django.contrib.auth import authenticate,login as auth_login # type: ignore
# from django.contrib import messages # type: ignore
# from .forms import BookingForm

# from . models import BookedPackage, Booking, Location

# from . models import Booking




# def register(request): 
#     if request.method == "POST":
#         username = request.POST['username']
#         fname = request.POST['fname']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         pass1 = request.POST['pass1']
#         pass2 = request.POST['pass2']
#         reg =Registration(username=username,fname=fname, email=email, phone=phone, pass1=pass1, pass2=pass2,)
#         if pass1==pass2:
#             reg.save()
#             return redirect('login')
#     return render(request,"register.html",)

# def login(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         # Authenticate the user
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             auth_login(request, user)  # Log the user in
#             messages.success(request, "You have successfully logged in.")
#             return redirect('profile')  # Redirect to the user's profile page
#         else:
#             messages.error(request, "Invalid username or password.")

#     return render(request, "login.html")

# def profile(request):
#     if request.method == 'POST':
#         from_station = request.POST.get('from_station')
#         to_station = request.POST.get('to_station')
#         date_in = request.POST.get('date_in')
#         # seat_list = request.POST.get('seat_list')
#         packages = Booking.objects.filter(from_location=from_station, to_location=to_station,date_in=date_in )
#         if packages:
#             return render(request, 'profile.html', {'packages':packages})
#         else:
#             return render(request, "profile.html")

#     return render(request,"profile.html")

# # def bus_packages(request):
# #     bus_data = None
# #     if request.method == 'POST':
# #         form = BookingForm(request.POST)
# #         if form.is_valid():
# #             from_location = form.cleaned_data['from_location']
# #             to_location = form.cleaned_data['to_location']
# #             date_in = form.cleaned_data['date_in']
# #             seat_list = form.cleaned_data['seat_list']
# #             no_of_persons = form.cleaned_data['no_of_persons']
            
# #             # Get available bus packages based on the selected locations
# #             bus_data = BusPackage.objects.filter(from_location=from_location, to_location=to_location)

# #     else:
# #         form = BookingForm()

# #     return render(request, 'profile.html', {'form': form, 'bus_data': bus_data})



# def book(request):
#     if request.method == 'POST':
#         package_id = request.POST.get('package_id')
#         package = get_object_or_404(Booking, id=package_id) 

#         # Render a details template with the package information
#         return render(request, 'book.html', {'package': package})

#     # Redirect or render a message if the request is invalid
#     return render(request, 'profile.html', {'error': 'Invalid request.'})




# # def view_bookings(request):
# #     # bookings = BookedPackage.objects.filter(username = request.user)
# #     # return render(request, "view_bookings.html", {'bookings':bookings})


# def book_package(request, book_id):
#     return render(request, "view_bookings.html")
#     # package = Booking.objects.get(id=book_id)
    
#     # booked_on=package.date_in
#     # total_price=package.price
#     # selected_seats = 2
#     # status = 'available'
#     # ins = BookedPackage(booked_on=booked_on, total_price=total_price, selected_seats=selected_seats, status=status)
#     # ins.save()

#     # return redirect('profile')


# def view_bookings(request):
#     return render(request, 'view_bookings.html')