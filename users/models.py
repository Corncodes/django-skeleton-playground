from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    """
    Custom User model extending Django's built-in AbstractUser.
    
    AbstractUser gives us everything Django's default 
    User has (username, password, email, is_staff, etc.) 
    PLUS the freedom to add our own fields.
    
    Think of AbstractUser as the base Iron Man suit.
    All the essentials are there. We're just adding 
    our own custom modifications on top.
    """
    # Additional fields for our custom user model
    email = models.EmailField(unique=True)
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('admin', 'Admin'),
        ('staff', 'Staff'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='customer'
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username