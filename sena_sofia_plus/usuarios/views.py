from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def saludar(request): #solicitud del usuariohacia el backend
    template=loader.get_template("saludar.html") 
    return HttpResponse(template.render())