from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'bookings'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('packages/', views.packages, name='packages'),
    path('blog/', views.blog, name='blog'),
    path('destination/', views.destination, name='destination'),
    path('tour/', views.tour, name='tour'),
    path('booking/', views.booking, name='booking'),
    path('gallery/', views.gallery, name='gallery'),
    path('guides/', views.guides, name='guides'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='bookings/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('pay/<int:booking_id>/', views.pay, name='pay'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('pay/<int:booking_id>/mpesa/', views.pay_mpesa, name='pay_mpesa'),
    path('payments/<int:payment_id>/status/', views.payment_status, name='payment_status'),
]