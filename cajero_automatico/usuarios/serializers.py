# usuarios/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import PerfilUsuario

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'is_active', 'date_joined', 'last_login']

class PerfilUsuarioSerializer(serializers.ModelSerializer):
    usuario = UserSerializer(read_only=True)
    nombre_completo = serializers.CharField(source='usuario.get_full_name', read_only=True)
    
    class Meta:
        model = PerfilUsuario
        fields = ['id', 'usuario', 'nombre_completo', 'cedula', 'telefono', 'direccion', 'saldo', 'fecha_registro', 'ultimo_acceso']