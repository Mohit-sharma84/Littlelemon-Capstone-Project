from django.shortcuts import render
from rest_framework import generics, permissions

from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer


def home(request):
    """Serves a static HTML page - proves Django is serving templated content."""
    return render(request, 'index.html')


class MenuItemsView(generics.ListCreateAPIView):
    """
    GET  /restaurant/menu/   -> list all menu items (anyone)
    POST /restaurant/menu/   -> create a menu item (authenticated users only)
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /restaurant/menu/<id>/  -> retrieve one item (anyone)
    PUT    /restaurant/menu/<id>/  -> update item (authenticated)
    DELETE /restaurant/menu/<id>/  -> delete item (authenticated)
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class BookingListView(generics.ListCreateAPIView):
    """
    GET  /restaurant/tables/   -> list all bookings (authenticated)
    POST /restaurant/tables/   -> create a booking (authenticated)
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /restaurant/tables/<id>/  -> retrieve one booking (authenticated)
    PUT    /restaurant/tables/<id>/  -> update booking (authenticated)
    DELETE /restaurant/tables/<id>/  -> cancel booking (authenticated)
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
