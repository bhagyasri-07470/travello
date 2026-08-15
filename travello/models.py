from django.db import models

# Create your models here.
class Destination(models.Model):
    name = models.CharField(max_length=100)
    desc  = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    img = models.ImageField(upload_to='destinations/')
    offer = models.BooleanField(default=False)  
   