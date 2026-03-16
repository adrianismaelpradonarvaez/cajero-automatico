# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from rest_framework import viewsets
from .models import PerfilUsuario
from .serializers import PerfilUsuarioSerializer, UserSerializer

# Vistas para la API REST
class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class PerfilUsuarioViewSet(viewsets.ModelViewSet):
    queryset = PerfilUsuario.objects.all()
    serializer_class = PerfilUsuarioSerializer

# Vista para registro de usuarios
def registro(request):
    if request.method == 'POST':
        # Obtener datos del formulario
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        cedula = request.POST.get('cedula')
        telefono = request.POST.get('telefono')
        direccion = request.POST.get('direccion')
        
        # Validaciones
        if password != password2:
            messages.error(request, 'Las contraseñas no coinciden')
            return render(request, 'core/registro.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya existe')
            return render(request, 'core/registro.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'El email ya está registrado')
            return render(request, 'core/registro.html')
        
        if PerfilUsuario.objects.filter(cedula=cedula).exists():
            messages.error(request, 'La cédula ya está registrada')
            return render(request, 'core/registro.html')
        
        # Crear usuario
        user = User.objects.create(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=make_password(password)
        )
        
        # El perfil se crea automáticamente por la señal
        # Actualizar datos del perfil
        perfil = user.perfil
        perfil.cedula = cedula
        perfil.telefono = telefono
        perfil.direccion = direccion
        perfil.save()
        
        messages.success(request, 'Usuario registrado exitosamente. Ahora puedes iniciar sesión.')
        return redirect('login')
    
    return render(request, 'core/registro.html')