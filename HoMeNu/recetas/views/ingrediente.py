from django.shortcuts import render, redirect, get_object_or_404
from ..models import Ingrediente
from ..forms import IngredienteForm
from django.contrib.auth.decorators import login_required


@login_required
def lista_ingredientes(request):
    ingredientes = Ingrediente.objects.all()
    return render(request, 'recetas/lista_ingredientes.html', {'ingredientes' : ingredientes})


@login_required
def crear_ingrediente(request):
    if request.method == 'POST':
        form = IngredienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_ingredientes')
    else:
        form = IngredienteForm()

    return render(request, 'recetas/crear_ingrediente.html', {'form': form})


@login_required
def editar_ingrediente(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    form = IngredienteForm(instance=ingrediente)

    if request.method == 'POST':

        # Guardar
        if request.POST.get("accion") == "guardar":
            form = IngredienteForm(request.POST, instance=ingrediente)
            if form.is_valid():
                form.save()
                return redirect('lista_ingredientes')

        # Borrar
        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_ingrediente', pk=pk)

    else:
        form = IngredienteForm(instance=ingrediente)

    return render(request, 'recetas/editar_ingrediente.html', {'form': form})


@login_required
def borrar_ingrediente(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)

    if request.method == "POST":
        ingrediente.delete()
        return redirect('lista_ingredientes')

    return render(request, 'core/confirmar_borrado.html', {'objeto': ingrediente})

