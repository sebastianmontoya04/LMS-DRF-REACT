from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    ROLES = (
        ('A', 'ADMINISTRADOR'),
        ('I', 'INSTRUCTOR'),
        ('E', 'ESTUDIANTE'),
    )
    roles = models.CharField(max_length=20, choices=ROLES, default='E')

    def __str__(self):
        return f"{self.username} - {self.get_roles_display()}"