from django.shortcuts import render, redirect, get_object_or_404
from ..models import UnidadMedida
from ..forms import UnidadMedidaForm
from django.contrib.auth.decorators import login_required


@login_required
def lista_unidades(request):
    unidades = UnidadMedida.objects.all()
    return render(request, 'recetas/lista_unidades.html', {'unidades' : unidades})


@login_required
def crear_unidad(request):
    if request.method == 'POST':
        form = UnidadMedidaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_unidades')
    else:
        form = UnidadMedidaForm()

    return render(request, 'recetas/crear_unidad.html', {'form': form})


@login_required
def editar_unidad(request, pk):
    unidad = get_object_or_404(UnidadMedida, pk=pk)

    if request.method == 'POST':

        # Guardar
        if request.POST.get("accion") == "guardar":
            form = UnidadMedidaForm(request.POST, instance=unidad)
            if form.is_valid():
                form.save()
                return redirect('lista_unidades')

        # Borrar
        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_unidad', pk=pk)

    else:
        form = UnidadMedidaForm(instance=unidad)

    return render(request, 'recetas/editar_unidad.html', {'form': form})


@login_required
def borrar_unidad(request, pk):
    unidad = get_object_or_404(UnidadMedida, pk=pk)

    if request.method == "POST":
        unidad.delete()
        return redirect('lista_unidades')

    return render(request, 'core/confirmar_borrado.html', {'objeto': unidad})
