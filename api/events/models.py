from django.db import models


# Create your models here.
class Event(models.Model):
    usgs_id = models.CharField(max_length=20, unique=True)  # USGS event identifier
    magnitude = models.FloatField()
    place = models.CharField(max_length=255)  # Human-readable location
    time = models.CharField(
        max_length=30
    )  # ISO time string (e.g., "2024-01-01T07:10:09Z")
    longitude = models.FloatField()
    latitude = models.FloatField()
    detail_url = models.CharField(max_length=500)  # Links to the USGS event page
    felt = models.IntegerField(default=0)  # Number of "felt" reports
    tsunami = models.BooleanField(default=False)  # Whether a tsunami alert was issued
    alert = models.CharField(
        max_length=10, default=""
    )  # Alert level (green/yellow/orange/red or empty)

    def __str__(self):
        return f"{self.usgs_id} - M{self.magnitude} @ {self.place}"
