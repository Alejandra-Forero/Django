from django.db import models
from usuarios.models import Usuario

# Create your models here.

class Aprendiz(Usuario): #herencia de la clase Usuario
    
    programa = models.CharField(max_length=120)
    ficha = models.CharField(max_length=30)
    competencias = models.TextField()
    resultados = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.documento} - {self.ficha} - {self.programa}"
