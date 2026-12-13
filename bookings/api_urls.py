from django.urls import path
from rest_framework.routers import DefaultRouter

from .api import (BookingViewSet, ContactViewSet, CsrfView, LoginView, LogoutView,
                  MeView, PackageViewSet, PaymentStatusView, RegisterView)

router = DefaultRouter()
router.register('packages', PackageViewSet, basename='package')
router.register('contact', ContactViewSet, basename='contact')
router.register('bookings', BookingViewSet, basename='booking')

urlpatterns = [
    path('auth/csrf/', CsrfView.as_view()),
    path('auth/register/', RegisterView.as_view()),
    path('auth/login/', LoginView.as_view()),
    path('auth/logout/', LogoutView.as_view()),
    path('auth/me/', MeView.as_view()),
    path('payments/<int:pk>/', PaymentStatusView.as_view()),
] + router.urls