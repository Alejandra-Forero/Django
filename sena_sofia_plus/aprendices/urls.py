from django.urls import path
from . import views
urlpatterns = [
    path("detalle/<int:documento>/", views.detalle_aprendiz, name="detalle_aprendiz"),
    path("lista_aprendices/", views.aprendices, name="lista_aprendices"),
]
