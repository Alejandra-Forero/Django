from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from usuarios.models import Usuario

def saludar(request): #solicitud del usuariohacia el backend
    template=loader.get_template("saludar.html") 
    return HttpResponse(template.render())

# crear una vista para mostrar la lista de usuarios de la base de datos

def usuarios(request): # vista
    template = loader.get_template("usuarios.html") # template
    usuarios = Usuario.objects.all().values() # modelo
    context = {
        "usuarios_html": usuarios
    }

    return HttpResponse(template.render(context, request))

# vista para mostrar el detalle dela lista de usuarios 

def detalle_usuario(request, documento):
    usuario = Usuario.objects.get(documento=documento)
    template = loader.get_template("detalle_usuario.html")
    context = {
        "usuario": usuario
    }

    return HttpResponse(template.render(context, request))

