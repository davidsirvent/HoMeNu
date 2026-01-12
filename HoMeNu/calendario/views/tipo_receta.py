from django.shortcuts import render, redirect
from ..models import TipoReceta
from ..forms import TipoRecetaForm
from django.contrib.auth.decorators import login_required

#@login_required
def lista_tipos_receta(request):
    tipos_receta = TipoReceta.objects.all()
    return render(request, 'calendario/lista_tipos_receta.html', {'tipos_receta' : tipos_receta})

#@login_required
def crear_tipo_receta(request):
    if request.method == 'POST':
        form = TipoRecetaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tipos_receta')
    else:
        form = TipoRecetaForm()

    return render(request, 'calendario/crear_tipo_receta.html', {'form': form})
