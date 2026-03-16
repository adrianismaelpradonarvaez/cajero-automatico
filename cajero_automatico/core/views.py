# core/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from transacciones.models import Transaccion
from django.db.models import Sum, Count
from django.contrib import messages
from usuarios.models import PerfilUsuario
from django.utils import timezone

# Página de inicio
def inicio(request):
    return render(request, 'core/inicio.html')

# Dashboard del usuario
@login_required
def dashboard(request):
    perfil = request.user.perfil
    transacciones = Transaccion.objects.filter(usuario=request.user)[:10]
    
    total_depositos = Transaccion.objects.filter(
        usuario=request.user, 
        tipo='deposito'
    ).aggregate(Sum('monto'))['monto__sum'] or 0
    
    total_retiros = Transaccion.objects.filter(
        usuario=request.user, 
        tipo='retiro'
    ).aggregate(Sum('monto'))['monto__sum'] or 0
    
    context = {
        'perfil': perfil,
        'transacciones': transacciones,
        'total_depositos': total_depositos,
        'total_retiros': total_retiros,
    }
    return render(request, 'core/dashboard.html', context)

# Depósito
@login_required
def deposito(request):
    if request.method == 'POST':
        monto = float(request.POST.get('monto', 0))
        if monto > 0:
            perfil = request.user.perfil
            perfil.saldo += monto
            perfil.save()
            
            Transaccion.objects.create(
                usuario=request.user,
                tipo='deposito',
                monto=monto,
                descripcion='Depósito en efectivo'
            )
            messages.success(request, f'Depósito de ${monto} realizado con éxito')
            return redirect('dashboard')
        else:
            messages.error(request, 'El monto debe ser mayor a 0')
    
    return render(request, 'core/deposito.html')

# Retiro
@login_required
def retiro(request):
    if request.method == 'POST':
        monto = float(request.POST.get('monto', 0))
        perfil = request.user.perfil
        
        if monto <= 0:
            messages.error(request, 'El monto debe ser mayor a 0')
        elif monto > perfil.saldo:
            messages.error(request, 'Saldo insuficiente')
        else:
            perfil.saldo -= monto
            perfil.save()
            
            Transaccion.objects.create(
                usuario=request.user,
                tipo='retiro',
                monto=monto,
                descripcion='Retiro de efectivo'
            )
            messages.success(request, f'Retiro de ${monto} realizado con éxito')
            return redirect('dashboard')
    
    return render(request, 'core/retiro.html')

# Transferencia
@login_required
def transferencia(request):
    if request.method == 'POST':
        monto = float(request.POST.get('monto', 0))
        destinatario_cedula = request.POST.get('destinatario')
        concepto = request.POST.get('concepto', '')  # Campo opcional
        perfil = request.user.perfil
        
        try:
            destinatario_perfil = PerfilUsuario.objects.get(cedula=destinatario_cedula)
            destinatario = destinatario_perfil.usuario
            
            if monto <= 0:
                messages.error(request, 'El monto debe ser mayor a 0')
            elif monto > perfil.saldo:
                messages.error(request, 'Saldo insuficiente')
            elif destinatario == request.user:
                messages.error(request, 'No puedes transferirte a ti mismo')
            else:
                # Realizar transferencia
                perfil.saldo -= monto
                perfil.save()
                
                destinatario_perfil.saldo += monto
                destinatario_perfil.save()
                
                # Crear descripción con concepto si existe
                descripcion = f'Transferencia a {destinatario.get_full_name()}'
                if concepto:
                    descripcion += f' - {concepto}'
                
                Transaccion.objects.create(
                    usuario=request.user,
                    tipo='transferencia',
                    monto=monto,
                    destinatario=destinatario,
                    descripcion=descripcion
                )
                
                messages.success(request, f'Transferencia de ${monto} a {destinatario.get_full_name()} realizada con éxito')
                return redirect('dashboard')
                
        except PerfilUsuario.DoesNotExist:
            messages.error(request, 'Usuario destinatario no encontrado')
    
    return render(request, 'core/transferencia.html')

# ===== PANEL DE ADMINISTRADOR =====
@staff_member_required
def admin_dashboard(request):
    # Estadísticas generales
    total_usuarios = User.objects.count()
    usuarios_activos = User.objects.filter(is_active=True).count()
    
    # Estadísticas de transacciones
    total_transacciones = Transaccion.objects.count()
    total_depositos = Transaccion.objects.filter(tipo='deposito').aggregate(Sum('monto'))['monto__sum'] or 0
    total_retiros = Transaccion.objects.filter(tipo='retiro').aggregate(Sum('monto'))['monto__sum'] or 0
    total_transferencias = Transaccion.objects.filter(tipo='transferencia').count()
    
    # Transacciones del día
    hoy = timezone.now().date()
    transacciones_hoy = Transaccion.objects.filter(fecha__date=hoy).count()
    monto_hoy = Transaccion.objects.filter(fecha__date=hoy).aggregate(Sum('monto'))['monto__sum'] or 0
    
    # Últimas 20 transacciones
    ultimas_transacciones = Transaccion.objects.all().order_by('-fecha')[:20]
    
    # Top usuarios por saldo
    top_usuarios_saldo = PerfilUsuario.objects.all().order_by('-saldo')[:10]
    
    # Usuarios recientes
    usuarios_recientes = User.objects.all().order_by('-date_joined')[:10]
    
    # Estadísticas por tipo de transacción (hoy)
    depositos_hoy = Transaccion.objects.filter(fecha__date=hoy, tipo='deposito').count()
    retiros_hoy = Transaccion.objects.filter(fecha__date=hoy, tipo='retiro').count()
    transferencias_hoy = Transaccion.objects.filter(fecha__date=hoy, tipo='transferencia').count()
    
    context = {
        'total_usuarios': total_usuarios,
        'usuarios_activos': usuarios_activos,
        'total_transacciones': total_transacciones,
        'total_depositos': total_depositos,
        'total_retiros': total_retiros,
        'total_transferencias': total_transferencias,
        'transacciones_hoy': transacciones_hoy,
        'monto_hoy': monto_hoy,
        'ultimas_transacciones': ultimas_transacciones,
        'top_usuarios_saldo': top_usuarios_saldo,
        'usuarios_recientes': usuarios_recientes,
        'depositos_hoy': depositos_hoy,
        'retiros_hoy': retiros_hoy,
        'transferencias_hoy': transferencias_hoy,
    }
    
    return render(request, 'core/admin_dashboard.html', context)