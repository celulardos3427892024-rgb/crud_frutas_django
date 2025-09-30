from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Fruta

# Create your views here.

def lista_frutas(request):
    """Vista para listar todas las frutas"""
    frutas = Fruta.objects.all()
    return render(request, 'frutas/lista_frutas.html', {'frutas': frutas})

def crear_fruta(request):
    """Vista para crear una nueva fruta"""
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        color = request.POST.get('color')
        precio = request.POST.get('precio')
        cantidad = request.POST.get('cantidad')
        descripcion = request.POST.get('descripcion')
        
        Fruta.objects.create(
            nombre=nombre,
            color=color,
            precio=precio,
            cantidad=cantidad,
            descripcion=descripcion
        )
        messages.success(request, 'Fruta creada exitosamente.')
        return redirect('lista_frutas')
    
    return render(request, 'frutas/crear_fruta.html')

def editar_fruta(request, id):
    """Vista para editar una fruta existente"""
    fruta = get_object_or_404(Fruta, id=id)
    
    if request.method == 'POST':
        fruta.nombre = request.POST.get('nombre')
        fruta.color = request.POST.get('color')
        fruta.precio = request.POST.get('precio')
        fruta.cantidad = request.POST.get('cantidad')
        fruta.descripcion = request.POST.get('descripcion')
        fruta.save()
        
        messages.success(request, 'Fruta actualizada exitosamente.')
        return redirect('lista_frutas')
    
    return render(request, 'frutas/editar_fruta.html', {'fruta': fruta})

def eliminar_fruta(request, id):
    """Vista para eliminar una fruta"""
    fruta = get_object_or_404(Fruta, id=id)
    
    if request.method == 'POST':
        fruta.delete()
        messages.success(request, 'Fruta eliminada exitosamente.')
        return redirect('lista_frutas')
    
    return render(request, 'frutas/eliminar_fruta.html', {'fruta': fruta})
