from django.shortcuts import render, get_object_or_404, redirect
from .models import Receta
from django.contrib import messages

def inicio(request):
    recetas = Receta.objects.all()[:5]  
    return render(request, 'inicio.html', {'recetas': recetas})

def lista_recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'recetas/lista_recetas.html', {'recetas': recetas})

def detalle_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)
    return render(request, 'detalle_receta.html', {'receta': receta})

def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        mensaje = request.POST.get('mensaje')
        if nombre and mensaje:
            messages.success(request, 'Mensaje enviado correctamente.')
            return redirect('contacto')
        else:
            messages.warning(request, 'Debes completar todos los campos.')
    return render(request, 'contacto.html')
