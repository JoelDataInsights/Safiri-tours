from datetime import timedelta

from django.contrib.auth import authenticate, login, logout
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from . import mpesa
from .models import Booking, ContactMessage, Package, Payment
from .payments import settle_payment, start_mpesa_payment
from .serializers import (BookingSerializer, ContactSerializer, PackageSerializer,
                          RegisterSerializer, UserSerializer)


class PackageViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PackageSerializer

    def get_queryset(self):
        return Package.objects.filter(is_active=True)


class ContactViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = ContactMessage.objects.none()
    serializer_class = ContactSerializer
    permission_classes = [AllowAny]


class BookingViewSet(mixins.CreateModelMixin, mixins.ListModelMixin,
                     mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        package = serializer.validated_data.get('package')
        persons = serializer.validated_data.get('persons', 1)
        extra = {'user': self.request.user}
        if package:
            extra['amount_due'] = package.price * persons
        serializer.save(**extra)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        booking = self.get_object()
        if booking.status == 'paid':
            return Response(
                {'detail': 'This booking is already paid. Please contact us to cancel or request a refund.'},
                status=status.HTTP_400_BAD_REQUEST)
        if booking.status == 'cancelled':
            return Response({'detail': 'This booking is already cancelled.'},
                            status=status.HTTP_400_BAD_REQUEST)
        booking.status = 'cancelled'
        booking.save(update_fields=['status'])
        return Response(self.get_serializer(booking).data)

    @action(detail=True, methods=['post'], url_path='pay/mpesa')
    def pay_mpesa(self, request, pk=None):
        booking = self.get_object()
        payload, code = start_mpesa_payment(booking, request.data.get('phone'))
        return Response(payload, status=code)


class PaymentStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        payment = get_object_or_404(Payment, pk=pk, booking__user=request.user)
        if payment.status == 'pending' and timezone.now() - payment.created_at > timedelta(seconds=5):
            code, desc = mpesa.stk_query(payment.checkout_request_id)
            if code is not None:
                payment = settle_payment(payment.checkout_request_id, code, desc)
        return Response({'status': payment.status, 'message': payment.result_desc,
                         'receipt': payment.receipt_number or ''})


@method_decorator(ensure_csrf_cookie, name='dispatch')
class CsrfView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({'detail': 'CSRF cookie set'})


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        login(request, user)
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        user = authenticate(request,
                            username=request.data.get('username', ''),
                            password=request.data.get('password', ''))
        if user is None:
            return Response({'detail': 'Invalid username or password.'},
                            status=status.HTTP_400_BAD_REQUEST)
        login(request, user)
        return Response(UserSerializer(user).data)


class LogoutView(APIView):
    def post(self, request):
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class MeView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        if request.user.is_authenticated:
            return Response(UserSerializer(request.user).data)
        return Response(None)