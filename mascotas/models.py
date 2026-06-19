from django.db import models
from django.db import models
from django.contrib.auth.models import User

class Mascota(models.Model):
    ESTADOS = [
        ('DISPONIBLE', 'Disponible para Adopción'),
        ('RESCATADO', 'En Recuperación'),
        ('ADOPTADO', 'Ya Adoptado'),
    ]
    
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=50, help_text="Perro, Gato, etc.")
    raza = models.CharField(max_length=100, blank=True, null=True)
    edad_estimada = models.CharField(max_length=50, blank=True)
    historia = models.TextField(help_text="¿Cómo fue rescatado?")
    estado = models.CharField(max_length=20, choices=ESTADOS, default='RESCATADO')
    fecha_registro = models.DateField(auto_now_add=True)

    def _str_(self):
        return f"{self.nombre} ({self.especie})"

class Donacion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    monto = models.DecimalField(max_digits=10, decimal_places=2, help_text="Monto en dinero")
    fecha = models.DateField(auto_now_add=True)
    comentario = models.TextField(blank=True)

    def _str_(self):
        return f"Donación de ${self.monto} - {self.fecha}"
