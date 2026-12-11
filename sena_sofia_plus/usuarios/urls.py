from django.urls import path
from . import views
urlpatterns = [
    path('saludar/', views.saludar, name='saludo'),
    path("lista/", views.usuarios, name="lista_usuarios"),
    path("detalle/<str:documento>/", views.detalle_usuario, name="detalle_usuario"),
   
]
