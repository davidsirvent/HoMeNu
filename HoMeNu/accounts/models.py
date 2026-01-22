from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):

    # Campos heredados de AbstractUser:
    #| Campo            | Tipo          |
    #| ---------------- | ------------- |
    #| username         | CharField     |
    #| email            | EmailField    |
    #| first_name       | CharField     |
    #| last_name        | CharField     |
    #| password         | CharField     |
    #| last_login       | DateTimeField |
    #| is_active        | Boolean       |
    #| is_staff         | Boolean       |
    #| is_superuser     | Boolean       |
    #| date_joined      | DateTimeField |
    #| groups           | M2M           |
    #| user_permissions | M2M           |

    # Campos personalizados
    telefono = models.CharField(max_length=20, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    
    # Métodos personalizados
    def nombre_completo(self):
        return f"{self.first_name} {self.last_name}"
