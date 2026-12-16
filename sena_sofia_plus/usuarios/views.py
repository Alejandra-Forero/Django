from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from usuarios.models import Usuario
from django.views.generic import TemplateView


#nuevas importaciones para el CRUD de usuarios
from.forms import UsuarioForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import(
    TemplateView,
    ListView,
    DetailView,
    UpdateView,
    DeleteView,
    CreateView,
    
)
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



#vista del panel principal
class DashboardView(TemplateView):
    template_name = 'dashboard.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Panel de control'
        context['total_usuarios'] = Usuario.objects.count()
        context['todos_usuarios'] = Usuario.objects.all()
        context['usuarios_activos'] = Usuario.objects.filter(estado=True).count()
        context['usuarios_inactivos'] = Usuario.objects.filter(estado=False).count()
        context['usuarios_recientes'] = Usuario.objects.order_by('-id')[:5]
        
        return context
    
    
#READ
class UsuarioListView(ListView):
    model = Usuario
    template_name = 'listar_usuarios.html'
    context_object_name = 'usuarios' #este recibira el ciclo for en el html
    ordering = ['-id']
    
#create
class UsuarioCreateView(SuccessMessageMixin, CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'form_usuario.html'
    success_url = reverse_lazy('lista_usuarios')
    success_message = 'el usuario %(nombre)s %(apellido)s fue creado exitosamente'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Registrar nuevo usuario'
        context['accion'] = 'Crear'
        return context
    def form_valid(self, form):
        messages.error(self.request, 'No sew pudo crear el usuario. Por favor, verifique los datos ingresados.')
        return super().form_valid(form)
    
#READ DE DETALLE
class UsuarioDetailView(DetailView):
    model = Usuario
    template_name = 'detalle_usuario.html'
    context_object_name = 'usuario'
    pk_url_kwarg = 'usuario_documento'
    
#UPDATE
class UsuarioUpdateView(SuccessMessageMixin, UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'form_usuario.html'
    pk_url_kwarg = 'usuario_documento'
    success_url = reverse_lazy('lista_usuarios')
    success_message = 'El usuario %(nombre)s %(apellido)s fue actualizado exitosamente'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Actualizar usuario'
        context['accion'] = 'Editar'
        return context
    def form_valid(self, form):
        messages.error(self.request, 'No se pudo actualizar el usuario. Por favor, verifique los datos ingresados.')
        return super().form_valid(form)
    
#DELETE
class UsuarioDeleteView(SuccessMessageMixin, DeleteView):
    # Delete (DeleteView) permite eliminar un usuario existente, identificado por su ID:
    model = Usuario
    pk_url_kwarg = 'usuario_id'     
    success_url = reverse_lazy('lista_usuarios')

    def form_valid(self, form):
        usuario = self.get_object()
        messages.warning(
            self.request, 
            f"El usuario '{usuario.nombre} {usuario.apellido}' ha sido eliminado exitosamente."
        )
        return super().form_valid(form)
    