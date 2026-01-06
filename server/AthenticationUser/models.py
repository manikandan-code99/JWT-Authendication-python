from django.contrib.auth.models import AbstractUser
from django.db import models

class UserCreate(AbstractUser):
    
    phone_number= models.CharField(max_length=10)