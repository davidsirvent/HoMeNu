from django.shortcuts import render, redirect, get_object_or_404
from ..models import Receta, IngredientesRecetas
from ..forms import RecetaForm
from ..forms import IngredientesRecetasFormset
from django.contrib.auth.decorators import login_required


@login_required
def inicio_recetas(request):
    return render(request, 'recetas/inicio.html')

@login_required
def lista_recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'recetas/lista_recetas.html', {'recetas' : recetas})

@login_required
def crear_receta(request):
    if request.method == 'POST':
        form = RecetaForm(request.POST)
        formset = IngredientesRecetasFormset(request.POST) # Le pasamos instance más tarde

        if form.is_valid():
            # Primero guardamos la receta y se le pasa como instance al formset
            receta = form.save()

            formset.instance = receta
            if formset.is_valid():
                formset.save()
                return redirect('lista_recetas')

    else:
        form = RecetaForm()
        formset = IngredientesRecetasFormset()

    return render(request, 'recetas/crear_receta.html', {'form': form, 'formset': formset})

@login_required
def editar_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)
    ingredientes = receta.ingredientes.all()

    form = RecetaForm(instance=receta)

    if request.method == 'POST':

        # Guardar
        if request.POST.get("accion") == "guardar":
            form = RecetaForm(request.POST, instance=receta)

            if form.is_valid():
                receta = form.save()
                return redirect('lista_recetas')

        # Borrar
        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_receta', pk=pk)

    else:
        form = RecetaForm(instance=receta)

    return render(request, 'recetas/editar_receta.html', {'form': form, 'receta': receta, 'ingredientes': ingredientes})

@login_required
def borrar_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)

    if request.method == "POST":
        receta.delete()
        return redirect('lista_recetas')

    return render(request, 'core/confirmar_borrado.html', {'objeto': receta})

@login_required
def crear_relacion_ingrediente(request, receta_pk):

    receta = get_object_or_404(Receta, pk=receta_pk)

    formset = IngredientesRecetasFormset()

    if request.method == 'POST':
        formset = IngredientesRecetasFormset(request.POST, instance=receta)

        if formset.is_valid():
            formset.save()
            ingredientes = receta.ingredientes.all()
            form = RecetaForm(instance=receta)
            return redirect('editar_receta', pk=receta.pk)

    return render(request, 'recetas/crear_relacion_ingrediente.html', {'formset': formset, 'receta' : receta})

@login_required
def borrar_relacion_ingrediente(request, receta_pk, ingrediente_pk):
    ingrediente_receta = get_object_or_404(IngredientesRecetas, pk=ingrediente_pk)

    if request.method == 'POST':
        ingrediente = ingrediente_receta.ingrediente
        receta = get_object_or_404(Receta, pk=receta_pk)
        receta.ingredientes.get(ingrediente=ingrediente).delete()
        return redirect('editar_receta', pk=receta.pk)

    return render(request, 'core/confirmar_borrado.html', {'objeto': ingrediente_receta})
