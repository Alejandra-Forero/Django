from django import forms
from .models import Usuario

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        
        #campo que se va a mostrar en el formulario
        fields = [
            'documento',
            'nombre',
            'apellido',
            'correo',
            'telefono',
            'direccion',
            'estado'
            ]
        #etiquetas que se van a mostrar en el formulario
        labels = {
            'documento': 'Documento de identidad',
            'nombre': 'Nombres',
            'apellido': 'Apellidos',
            'correo': 'Correo electrónico',
            "telefono": 'Teléfono/celular',
            'direccion': 'Dirección de residencia',
            'estado': 'Usuario activo en el sistema',
        }
        #artefactos de los campos del formulario, como clases de CSS y atributos HTML
        widgets = {
            'documento': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Ej: 1234567890'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Alejandra'
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Forero'
            }),
            'correo': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: alejandra.forero@ejemplo.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 3001234567'
            }),
            'direccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Calle 123 # 45-67'
            }),
            'estado': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        
        #validacion personalizada en el servidor para asegurar solo digitos
        
    def clean_documento(self):
        documento = self.cleaned_data.get('documento')
        if  documento and not documento.isdigit():
            raise forms.ValidationError("El documento debe contener solo dígitos.")
        return documento
        
