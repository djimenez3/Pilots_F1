from django.db import models

class Equipo(models.Model):
    nombre = models.CharField(max_length=100)
    pais = models.CharField(max_length=50, default="Desconocido")

    def __str__(self):
        return self.nombre

class Pilot(models.Model):
    nom = models.CharField(max_length=100)

    equip = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name="pilotos")
    debut = models.IntegerField()

    circuits = models.TextField(help_text="Lista de circuitos separados por comas")

    def __str__(self):
        return self.nom