from django.urls import path
from . import views
urlpatterns = [
    path('saludar/', views.saludar, name='saludo'),
    path("lista/", views.usuarios, name="lista_usuarios"),
    path("detalle/<str:documento>/", views.detalle_usuario, name="detalle_usuario"),
    #CRUD de usuarios
    path("crear/", views.CreateView.as_view(), name="crear_usuario"),
    path('<int:usuario_documento>/editar/', views.UpdateView.as_view(), name="editar_usuario"),
    path('<int:usuario_documento>/eliminar/', views.DeleteView.as_view(), name="eliminar_usuario"),
   
]
