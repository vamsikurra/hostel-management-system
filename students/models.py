from django.db import models

# Create your models here.
class Student(models.Model):
    full_name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    phone_number=models.CharField(max_length=15,blank=True)
    age=models.IntegerField()
    course=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.full_name
