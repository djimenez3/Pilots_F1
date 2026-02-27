from django.shortcuts import render, redirect, get_object_or_404
from .models import Pilot
from .forms import PilotForm
# 1. LLISTAR
def lista_pilotos(request):
    pilotos = Pilot.objects.all()
    return render(request, 'pilots/llista.html', {'pilotos': pilotos})

# 2. CREAR
def crear_piloto(request):
    if request.method == 'POST':
        form = PilotForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_pilotos')
    else:
        form = PilotForm()
    return render(request, 'pilots/form_piloto.html', {'form': form, 'titulo': 'Afegir Pilot'})

# 3. EDITAR (Update)
def editar_piloto(request, pk):
    piloto = get_object_or_404(Pilot, pk=pk)
    if request.method == 'POST':
        form = PilotForm(request.POST, instance=piloto)
        if form.is_valid():
            form.save()
            return redirect('lista_pilotos')
    else:
        form = PilotForm(instance=piloto)
    return render(request, 'pilots/form_piloto.html', {'form': form, 'titulo': 'Editar Pilot'})

# 4. ESBORRAR (Delete)
def borrar_piloto(request, pk):
    piloto = get_object_or_404(Pilot, pk=pk)
    if request.method == 'POST':
        piloto.delete()
        return redirect('lista_pilotos')
    return render(request, 'pilots/confirmar_borrado.html', {'piloto': piloto})