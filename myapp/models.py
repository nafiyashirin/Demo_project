from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Course(models.Model):
    title        = models.CharField(max_length=200)
    description  = models.CharField(max_length=500,blank=True, null=True)
    created_by   = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_courses',null=True,blank=True)
    created_time = models.DateTimeField(blank=True, null=True)
    students     = models.ManyToManyField(User, related_name='enrolled_courses', blank=True)


