# transacciones/serializers.py
from rest_framework import serializers
from .models import Transaccion
from django.contrib.auth.models import User

class TransaccionSerializer(serializers.ModelSerializer):
    usuario_nombre = serializers.CharField(source='usuario.get_full_name', read_only=True)
    destinatario_nombre = serializers.CharField(source='destinatario.get_full_name', read_only=True)
    
    class Meta:
        model = Transaccion
        fields = ['id', 'usuario', 'usuario_nombre', 'tipo', 'monto', 'fecha', 'descripcion', 'estado', 'destinatario', 'destinatario_nombre']