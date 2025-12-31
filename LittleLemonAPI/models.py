from django.db import models


class Menu(models.Model):
    """Menu model for restaurant menu items"""
    title = models.CharField(max_length=255, db_index=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, db_index=True)
    inventory = models.IntegerField(default=0)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f"{self.title} - ${self.price}"


class Booking(models.Model):
    """Table booking model"""
    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField()
    booking_date = models.DateTimeField()

    class Meta:
        ordering = ['booking_date']

    def __str__(self):
        return f"{self.name} - {self.no_of_guests} guests on {self.booking_date}"
