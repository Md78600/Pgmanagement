from django.db import models

class Room(models.Model):
    ROOM_CHOICES = [('AC', 'AC'), ('Non-AC', 'Non-AC')]
    FOOD_CHOICES = [('With Food', 'With Food'), ('Without Food', 'Without Food')]

    room_no = models.CharField(max_length=10)
    type = models.CharField(max_length=10, choices=ROOM_CHOICES)
    food_facility = models.CharField(max_length=20, choices=FOOD_CHOICES)

    def __str__(self):
        return f"Room {self.room_no}"

class Bed(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="beds")
    bed_no = models.CharField(max_length=10)
    monthly_rent = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.room.room_no} - Bed {self.bed_no}"

class Resident(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, default="") # Naya Field
    address = models.TextField(default="")
    assigned_bed = models.ForeignKey(Bed, on_delete=models.SET_NULL, null=True)
    joining_date = models.DateField()
    has_paid = models.BooleanField(default=False) # Naya Field: True matlab Paid, False matlab Pending

    def __str__(self):
        return f"{self.name} - {'Paid' if self.has_paid else 'Pending'}"