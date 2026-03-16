from django.db import models

# Create your models here.

class Menu(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='menu_images')

    def __str__(self):
        return self.name
    
class Booking(models.Model):
    first_name = models.CharField(max_length=200)
    reservation_date = models.DateField()
    reservation_slot = models.IntegerField()

    def __str__(self):
        return f"{self.first_name} - {self.reservation_date} - {self.reservation_slot}"