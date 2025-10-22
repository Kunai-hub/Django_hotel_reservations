from django.db import models


class HotelRoom(models.Model):
    description = models.TextField()
    price_per_night = models.DecimalField(decimal_places=2, max_digits=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Hotel Room {self.pk}: {self.description} - {self.price_per_night}"


class Booking(models.Model):
    room = models.ForeignKey(
        HotelRoom, on_delete=models.CASCADE, related_name="bookings"
    )
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["room", "start_date", "end_date"]),
            models.Index(fields=["room"]),
        ]

    def __str__(self):
        return f"Booking {self.pk} for room {self.room_id}: {self.start_date} to {self.end_date}"
