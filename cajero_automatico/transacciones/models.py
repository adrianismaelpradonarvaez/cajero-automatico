# transacciones/models.py
from django.db import models
from django.contrib.auth.models import User
from usuarios.models import PerfilUsuario

class Transaccion(models.Model):
    TIPO_TRANSACCION = [
        ('deposito', 'Depósito'),
        ('retiro', 'Retiro'),
        ('transferencia', 'Transferencia'),
    ]
    
    ESTADO_TRANSACCION = [
        ('completada', 'Completada'),
        ('pendiente', 'Pendiente'),
        ('cancelada', 'Cancelada'),
    ]
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transacciones')
    tipo = models.CharField(max_length=20, choices=TIPO_TRANSACCION)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    descripcion = models.CharField(max_length=200, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_TRANSACCION, default='completada')
    
    # Para transferencias
    destinatario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='transacciones_recibidas')
    
    def __str__(self):
        return f"{self.usuario.username} - {self.tipo} - ${self.monto} - {self.fecha.strftime('%d/%m/%Y %H:%M')}"
    
    class Meta:
        ordering = ['-fecha']
        verbose_name = "Transacción"
        verbose_name_plural = "Transacciones"