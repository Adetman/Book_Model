from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)

class pupils(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

