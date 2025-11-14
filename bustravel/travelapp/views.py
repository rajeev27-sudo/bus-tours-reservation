from django.shortcuts import redirect, render, get_object_or_404 # type: ignore
from .models import Registration,Location,BusTourPackage,Booking
from django.contrib.auth import authenticate,login as auth_login # type: ignore
from django.contrib import messages # type: ignore
import datetime
#from .forms import BookingForm

#from . models import BookedPackage, Booking, Location

#from . models import Booking


# Create your views here.
def index(request):
    return render(request,"index.html")
def about(request):
    return render(request,"about.html",)

def contact(request):
    return render(request,"contact.html",)
def register(request): 
    if request.method == "POST":
        username = request.POST['username']
        fname = request.POST['fname']
        email = request.POST['email']
        phone = request.POST['phone']
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']
        reg =Registration(username=username,fname=fname, email=email, phone=phone, pass1=pass1, pass2=pass2,)
        if pass1==pass2:
            reg.save()
            return redirect('login')
    return render(request,"register.html",)

def login(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        pwd = request.POST.get('password')

        # Authenticate the user
        #user = authenticate(request, username=name, pass1=pwd)
        reg=Registration.objects.get(username=name, pass1=pwd)
        if reg is  not None:
            #auth_login(request, reg)  # Log the user in
            request.session['user_id'] = reg.id
            messages.success(request, f"You have successfully logged in.{type(request.user)}")
            #bus='vgbhjk'
            return redirect('profile')  # Redirect to the user's profile page
        else:
            messages.error(request, "Invalid username or password.")

        return redirect('profile')
    return render(request, "login.html")


def profile(request):
    if request.method == 'POST':
        from_station = request.POST.get('from_station')
        to_station = request.POST.get('to_station')
        date_in = request.POST.get('date_in')
        seat = request.POST.get('seat')
        packages = BusTourPackage.objects.filter(from_place=from_station, to_place=to_station,start_date=date_in , seat=seat)
        if packages:
            return render(request, 'profile.html', {'packages':packages})
        else:
            return render(request, "profile.html")

    loc=Location.objects.all()
    return render(request,"profile.html", {'loc':loc})


def view_bookings(request):
    user_id = request.session.get('user_id')
    bookings = Booking.objects.filter(user_id=user_id).select_related('package')  # Fetch bookings for the logged-in user
    return render(request, "view_bookings.html", {'bookings': bookings})


def book(request,pk):
    
    if request.method == 'POST':
        user =  request.session.get('user_id')   #request.user#request.session.get('bususerid')
        pid = request.POST['package_id']
        package = get_object_or_404(BusTourPackage, id=pid)
        bdate = datetime.date.today()
        num_people = request.POST['selected_seats']
        bok =Booking(user_id=user,package=package, booking_date=bdate, num_people=num_people)
        #if pass1==pass2:
        #bok.user_id=request.user
        bok.save()
        
        return redirect('book_success')
    package = BusTourPackage.objects.get(id=pk) 
    return render(request, 'book.html', {'package': package})
       
def book_success(request):
     return render(request, 'book_success.html')

def cancel_booking(request, booking_id):
    if request.method == "POST":
        booking = get_object_or_404(Booking, id=booking_id)
        booking.delete()
        messages.success(request, "Booking has been successfully cancelled.")
    return redirect('view_bookings')  # Redirect to the bookings page after cancellation

    #     # Render a details template with the package information
    #     return render(request, 'book.html', {'package': package})

    # Redirect or render a message if the request is invalid
   # return render(request, 'book.html', {'error': 'Invalid request.'})
