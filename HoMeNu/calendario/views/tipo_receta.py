from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Max
from ..models import TipoReceta
from ..forms import TipoRecetaForm
from django.contrib.auth.decorators import login_required

@login_required
def lista_tipos_receta(request):
    tipos_receta = TipoReceta.objects.all()
    return render(request, 'calendario/lista_tipos_receta.html', {'tipos_receta' : tipos_receta})

@login_required
def crear_tipo_receta(request):
    if request.method == 'POST':
        form = TipoRecetaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tipos_receta')
    else:
        consulta_max_orden = TipoReceta.objects.aggregate(max_orden=Max('orden'))
        max_orden = consulta_max_orden.get('max_orden') or 0
        form = TipoRecetaForm(initial={'orden': (max_orden + 1)})

    return render(request, 'calendario/crear_tipo_receta.html', {'form': form})

@login_required
def editar_tipo_receta(request, pk):
    tipo_receta = get_object_or_404(TipoReceta, pk=pk)
    form = TipoRecetaForm(instance=tipo_receta)

    if request.method == 'POST':

        # Guardar
        if request.POST.get("accion") == "guardar":
            form = TipoRecetaForm(request.POST, instance=tipo_receta)
            if form.is_valid():
                form.save()
                return redirect('lista_tipos_receta')

        # Borrar
        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_tipo_receta', pk=pk)

    return render(request, 'calendario/editar_tipo_receta.html', {'form': form})

@login_required
def borrar_tipo_receta(request, pk):
    tipo_receta = get_object_or_404(TipoReceta, pk=pk)

    if request.method == "POST":
        orden_borrado = tipo_receta.orden
        tipo_receta.delete()

        tipos = TipoReceta.objects.filter(orden__gt=orden_borrado)
        for tipo in tipos:
            tipo.orden -= 1
            tipo.save()

        return redirect('lista_tipos_receta')

    return render(request, 'core/confirmar_borrado.html', {'objeto': tipo_receta})

@login_required
def modificar_orden_tipo_receta(request, pk):
    tipo_receta = get_object_or_404(TipoReceta, pk=pk)

    if request.method == "POST":
        orden = tipo_receta.orden

        nuevo_orden = orden + 1 if request.POST.get("accion") == "down" else orden - 1

        consulta_max_orden = TipoReceta.objects.aggregate(max_orden=Max('orden'))
        max_orden = consulta_max_orden.get('max_orden') or 0

        if 1 <= nuevo_orden <= max_orden:
            aux_tipo_receta = TipoReceta.objects.filter(orden=nuevo_orden).first()
            if aux_tipo_receta is not None:
                aux_tipo_receta.orden = orden
                aux_tipo_receta.save()

            tipo_receta.orden = nuevo_orden
            tipo_receta.save()

    tipos_receta = TipoReceta.objects.all()
    return render(request, 'calendario/lista_tipos_receta.html', {'tipos_receta' : tipos_receta})
