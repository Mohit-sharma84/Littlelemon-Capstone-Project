from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='menu-item-detail'),

    path('tables/', views.BookingListView.as_view(), name='booking-list'),
    path('tables/<int:pk>/', views.BookingDetailView.as_view(), name='booking-detail'),
]
