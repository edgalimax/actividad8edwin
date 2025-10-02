
from django.shortcuts import render, redirect, get_object_or_404
from .models import Estudiante, Publicacion
from .forms import EstudianteForm, PublicacionForm

def index(request):
    return render(request, 'home/index.html')

def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'home/lista_estudiantes.html', {'estudiantes': estudiantes})

def nuevo_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'home/nuevo_estudiante.html', {'form': form})

def editar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, id=id)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm(instance=estudiante)
    return render(request, 'home/editar_estudiante.html', {'form': form})

def eliminar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, id=id)
    estudiante.delete()
    return redirect('lista_estudiantes')

def lista_publicaciones(request):
    publicaciones = Publicacion.objects.select_related('autor','autorizador').all()
    return render(request, 'home/lista_publicaciones.html', {'publicaciones': publicaciones})

def nueva_publicacion(request):
    if request.method == 'POST':
        form = PublicacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_publicaciones')
    else:
        form = PublicacionForm()
    return render(request, 'home/nueva_publicacion.html', {'form': form})


from django.shortcuts import get_object_or_404

def ver_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, id=id)
    return render(request, 'ver_estudiante.html', {'estudiante': estudiante})
