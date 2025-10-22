from django.urls import path

from .views import (
    HotelRoomCreateView,
    HotelRoomDeleteView,
    HotelRoomListView,
    BookingCreateView,
    BookingDeleteView,
    BookingListView,
)

urlpatterns = [
    path("rooms/create/", HotelRoomCreateView.as_view(), name="room-create"),
    path("rooms/delete/", HotelRoomDeleteView.as_view(), name="room-delete"),
    path("rooms/", HotelRoomListView.as_view(), name="room-list"),
    path("booking/create/", BookingCreateView.as_view(), name="booking-create"),
    path("booking/delete/", BookingDeleteView.as_view(), name="booking-delete"),
    path("booking/", BookingListView.as_view(), name="booking-list"),
]
