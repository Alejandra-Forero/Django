from django.db import models

# Create your models here.

class Usuario(models.Model): #tambioen llamada herencia de padres a hijo
    documento = models.CharField(max_length=20, unique=True) #con unique true no se repite el documento de identidad es "unico"
    nombre = models.CharField(max_length=50) #charfield es un campo de texto con un maximo de 50 caracteres
    apellido = models.CharField(max_length=50)       
    correo= models.EmailField(unique=True)
    telefono = models.CharField(max_length=10)
    direccion = models.CharField(max_length=100)
    
    estado=models.BooleanField(default=True) #campo booleanop


    def __str__(self): #selt (yo mismo) es el objeto que se esta creando y el metodo str es para mostrar el objeto en forma de cadena de texto
        return f"{self.nombre} {self.apellido} - {self.documento}"