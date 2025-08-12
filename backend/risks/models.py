from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.username

class Riesgo(models.Model):
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField()
    is_deleted = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True) # Solo actúa al crear el objeto por primera vez.
    actualizado_en = models.DateTimeField(auto_now=True) # Se actualiza cada vez que se guarda el objeto.

    def __str__(self):
        return self.nombre

class Control(models.Model):
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField()
    riesgo = models.ForeignKey(Riesgo, related_name='controles', on_delete=models.CASCADE) # Relación con Riesgo. Si se elimina un Riesgo, se eliminan sus Controles.
    is_deleted = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre