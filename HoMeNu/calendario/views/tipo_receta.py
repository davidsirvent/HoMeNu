from django.shortcuts import render, redirect, get_object_or_404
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
        form = TipoRecetaForm()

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
        tipo_receta.delete()
        return redirect('lista_tipos_receta')

    return render(request, 'core/confirmar_borrado.html', {'objeto': tipo_receta})
