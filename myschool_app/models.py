from django.db import models
from.models import *
from cloudinary.models import CloudinaryField

# Create your models here.
class Teacher(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    email=models.EmailField()
    image=CloudinaryField('image', null=True)

    def __str__(self):
        return self.first_name

class School(models.Model):
    school_name=models.CharField(max_length=80)
    address =models.TextField()
    location=models.CharField(max_length=80)
    teacher=models.ForeignKey(Teacher, on_delete=models.CASCADE)

    def __str__(self):
        return self.school_name
    
class Subscriber(models.Model):
    email= models.EmailField(unique=True)
    created_at =models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email