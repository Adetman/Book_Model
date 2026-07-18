from django.shortcuts import render
from . import models

# Create your views here.
# Method A: Using save()
pupil_one = models.Pupils(name="Alice", age=12)
pupil_one.save()

# Method B: Using create()
pupil_two = models.Pupils.objects.create(name="Bob", age=14)
