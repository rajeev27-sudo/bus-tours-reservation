from django.urls import path,include
from .import views
urlpatterns = [
   
    path('',views.index,name='index'),
    path('about',views.about,name='about'),
    path('contact',views.contact,name='contact'),
    path('login',views.login,name='login'),
    path('register',views.register,name='register'),
    path('profile',views.profile,name='profile'),
    path('view_bookings',views.view_bookings,name='view_bookings'),
    path('book/<str:pk>/',views.book,name='book'),
    path('book_success',views.book_success,name='book_success'),
    path('cancel_booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

]
