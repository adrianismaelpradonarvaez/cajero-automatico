# transacciones/admin.py
from django.contrib import admin
from .models import Transaccion

@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'tipo', 'monto', 'fecha', 'estado', 'destinatario']
    list_filter = ['tipo', 'estado', 'fecha']
    search_fields = ['usuario__username', 'usuario__first_name', 'usuario__last_name', 'descripcion']
    readonly_fields = ['fecha']
    
    fieldsets = (
        ('Información de la Transacción', {
            'fields': ('usuario', 'tipo', 'monto', 'descripcion', 'estado')
        }),
        ('Transferencia', {
            'fields': ('destinatario',),
            'classes': ('collapse',)
        }),
        ('Fecha', {
            'fields': ('fecha',)
        }),
    )