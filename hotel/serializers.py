from rest_framework import serializers

from .models import HotelRoom, Booking


class HotelRoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelRoom
        fields = ["id", "description", "price_per_night"]


class HotelRoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelRoom
        fields = "__all__"


class BookingCreateSerializer(serializers.ModelSerializer):
    start_date = serializers.DateField(input_formats=("%Y-%m-%d",))
    end_date = serializers.DateField(input_formats=("%Y-%m-%d",))

    class Meta:
        model = Booking
        fields = ["id", "room", "start_date", "end_date"]

    def validate(self, data):
        if data["start_date"] > data["end_date"]:
            raise serializers.ValidationError("Start date must be before end date")
        return data


class BookingListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"
