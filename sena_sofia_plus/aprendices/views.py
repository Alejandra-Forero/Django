
from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from aprendices.models import Aprendiz


# Create your views here.
def aprendices(request):  # vista
    lista = Aprendiz.objects.all()  # modelo
    template = loader.get_template("aprendices.html")  # template
    context = {
        "aprendices": lista,
    }
    return render(request, "aprendices.html", context)
#detalle de aprendiz
def detalle_aprendiz(request, documento):  # vista
    template = loader.get_template("detalle_aprendiz.html")  # template
    aprendiz = Aprendiz.objects.get(documento=documento)  # modelo
    context = {
        "aprendiz": aprendiz,
    }
    return render(request, "detalle_aprendiz.html", context)        