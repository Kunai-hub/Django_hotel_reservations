from django.db import transaction
from django.db.models import Q
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import HotelRoom, Booking
from .serializers import (
    HotelRoomCreateSerializer,
    HotelRoomListSerializer,
    BookingCreateSerializer,
)


# Hotel Rooms
class HotelRoomCreateView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = HotelRoomCreateSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST
            )
        room = serializer.save()

        return Response({"room_id": room.id}, status=status.HTTP_201_CREATED)


class HotelRoomDeleteView(APIView):
    def delete(self, request, *args, **kwargs):
        room_id = request.data.get("room_id") or request.query_params.get("room_id")

        if not room_id:
            return Response(
                {"error": "Room ID is required"}, status=status.HTTP_400_BAD_REQUEST
            )
        room = HotelRoom.objects.filter(pk=room_id).first()

        if not room:
            return Response(
                {"error": f"Room with id {room_id} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        room.delete()

        return Response(
            {"result": f"Room {room_id} deleted"}, status=status.HTTP_200_OK
        )


class HotelRoomListView(APIView):
    def get(self, request, *args, **kwargs):
        sort = request.query_params.get("sort_by", "created")
        order = request.query_params.get("order", "asc")

        if sort not in ("price", "created"):
            return Response(
                {"error": "sort must me 'price' or 'created'"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if order not in ("asc", "desc"):
            return Response(
                {"error": "order must me 'asc' or 'desc'"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if sort == "price":
            field = "price_per_night"
        else:
            field = "created_at"

        if order == "desc":
            field = "-" + field
        rooms = HotelRoom.objects.all().order_by(field)
        serializer = HotelRoomListSerializer(rooms, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


# Bookings
class BookingCreateView(APIView):
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        room_id = request.data.get("room_id") or request.query_params.get("room_id")
        start = request.data.get("start_date") or request.query_params.get("start_date")
        end = request.data.get("end_date") or request.query_params.get("end_date")

        if not room_id:
            return Response(
                {"error": "Room ID is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        if not start or not end:
            return Response(
                {"error": "start and end dates are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        room = HotelRoom.objects.filter(pk=room_id).first()

        if not room:
            return Response(
                {"error": f"Room with id {room_id} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        payload = {
            "room": room_id,
            "start_date": start,
            "end_date": end,
        }
        serializer = BookingCreateSerializer(data=payload)

        if not serializer.is_valid():
            return Response(
                {"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST
            )
        new_start = serializer.validated_data["start_date"]
        new_end = serializer.validated_data["end_date"]
        overlapping = (
            Booking.objects.filter(
                room_id=room_id,
            )
            .filter(~(Q(end_date__lt=new_start) | Q(start_date__gt=new_end)))
            .exists()
        )

        if overlapping:
            return Response(
                {"error": f"Room with id {room_id} is already booked for this dates"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        booking = serializer.save()

        return Response({"booking_id": booking.id}, status=status.HTTP_201_CREATED)


class BookingDeleteView(APIView):
    def delete(self, request, *args, **kwargs):
        booking_id = request.data.get("booking_id") or request.query_params.get(
            "booking_id"
        )

        if not booking_id:
            return Response(
                {"error": "Booking ID is required"}, status=status.HTTP_400_BAD_REQUEST
            )
        booking = Booking.objects.filter(pk=booking_id).first()

        if not booking:
            return Response(
                {"error": f"Booking with id {booking_id} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        booking.delete()

        return Response(
            {"result": f"Booking {booking_id} deleted"}, status=status.HTTP_200_OK
        )


class BookingListView(APIView):
    def get(self, request, *args, **kwargs):
        room_id = request.data.get("room_id") or request.query_params.get("room_id")

        if not room_id:
            return Response(
                {"error": "Room ID is required"}, status=status.HTTP_400_BAD_REQUEST
            )
        room = HotelRoom.objects.filter(pk=room_id).first()

        if not room:
            return Response(
                {"error": f"Room with id {room_id} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        bookings = Booking.objects.filter(room_id=room_id).order_by("start_date")

        if not bookings:
            return Response(
                {"result": f"Not found bookings for room {room_id}"},
                status=status.HTTP_404_NOT_FOUND,
            )
        result = [
            {
                "booking_id": b.pk,
                "start_date": b.start_date.isoformat(),
                "end_date": b.end_date.isoformat(),
            }
            for b in bookings
        ]

        return Response(result, status=status.HTTP_200_OK)
