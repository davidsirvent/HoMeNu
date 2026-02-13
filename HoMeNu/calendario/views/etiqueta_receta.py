from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Max
from ..models import EtiquetaReceta
from ..forms import EtiquetaRecetaForm
from django.contrib.auth.decorators import login_required

@login_required
def lista_etiquetas_receta(request):
    etiquetas_receta = EtiquetaReceta.objects.all()
    return render(request, 'calendario/lista_etiquetas_receta.html', {'etiquetas_receta' : etiquetas_receta})

@login_required
def crear_etiqueta_receta(request):
    if request.method == 'POST':
        form = EtiquetaRecetaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_etiquetas_receta')
    else:
        consulta_max_orden = EtiquetaReceta.objects.aggregate(max_orden=Max('orden'))
        max_orden = consulta_max_orden.get('max_orden') or 0
        form = EtiquetaRecetaForm(initial={'orden': (max_orden + 1)})

    return render(request, 'calendario/crear_etiqueta_receta.html', {'form': form})

@login_required
def editar_etiqueta_receta(request, pk):
    etiqueta_receta = get_object_or_404(EtiquetaReceta, pk=pk)
    form = EtiquetaRecetaForm(instance=etiqueta_receta)

    if request.method == 'POST':

        # Guardar
        if request.POST.get("accion") == "guardar":
            form = EtiquetaRecetaForm(request.POST, instance=etiqueta_receta)
            if form.is_valid():
                form.save()
                return redirect('lista_etiquetas_receta')

        # Borrar
        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_etiqueta_receta', pk=pk)

    return render(request, 'calendario/editar_etiqueta_receta.html', {'form': form})

@login_required
def borrar_etiqueta_receta(request, pk):
    etiqueta_receta = get_object_or_404(EtiquetaReceta, pk=pk)

    if request.method == "POST":
        orden_borrado = etiqueta_receta.orden
        etiqueta_receta.delete()

        etiquetas = EtiquetaReceta.objects.filter(orden__gt=orden_borrado)
        for eti in etiquetas:
            eti.orden -= 1
            eti.save()

        return redirect('lista_etiquetas_receta')

    return render(request, 'core/confirmar_borrado.html', {'objeto': etiqueta_receta})

@login_required
def modificar_orden_etiqueta_receta(request, pk):
    etiqueta_receta = get_object_or_404(EtiquetaReceta, pk=pk)

    if request.method == "POST":
        orden = etiqueta_receta.orden

        nuevo_orden = orden + 1 if request.POST.get("accion") == "down" else orden - 1

        consulta_max_orden = EtiquetaReceta.objects.aggregate(max_orden=Max('orden'))
        max_orden = consulta_max_orden.get('max_orden') or 0

        if 1 <= nuevo_orden <= max_orden:
            aux_etiqueta_receta = EtiquetaReceta.objects.filter(orden=nuevo_orden).first()
            if aux_etiqueta_receta is not None:
                aux_etiqueta_receta.orden = orden
                aux_etiqueta_receta.save()

            etiqueta_receta.orden = nuevo_orden
            etiqueta_receta.save()

    etiquetas_receta = EtiquetaReceta.objects.all()
    return render(request, 'calendario/lista_etiquetas_receta.html', {'etiquetas_receta' : etiquetas_receta})
