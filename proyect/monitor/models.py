# para vincular la base de datos DTO a DAO

# Create your models here.
from django.db import models

class Equipo(models.Model):
    numero_serie = models.CharField(max_length=100, unique=True)
    modelo = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.modelo} - {self.numero_serie} ({self.ciudad}, {self.direccion})"


class Lectura(models.Model):
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='lecturas')
    temperatura_entrada = models.FloatField()     # °C
    temperatura_trabajo = models.FloatField()     # °C
    corriente_trabajo = models.FloatField()       # A
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']  # la más reciente primero

    def __str__(self):
        return f"{self.equipo} @ {self.timestamp:%Y-%m-%d %H:%M:%S}"
