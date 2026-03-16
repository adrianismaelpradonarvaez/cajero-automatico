# usuarios/admin.py
from django.contrib import admin
from .models import PerfilUsuario

@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'cedula', 'telefono', 'saldo', 'fecha_registro']
    list_filter = ['fecha_registro']
    search_fields = ['usuario__username', 'usuario__first_name', 'usuario__last_name', 'cedula']
    readonly_fields = ['fecha_registro', 'ultimo_acceso']
    
    fieldsets = (
        ('Información de Usuario', {
            'fields': ('usuario', 'cedula', 'telefono', 'direccion')
        }),
        ('Información Financiera', {
            'fields': ('saldo',)
        }),
        ('Fechas', {
            'fields': ('fecha_registro', 'ultimo_acceso'),
            'classes': ('collapse',)
        }),
    )