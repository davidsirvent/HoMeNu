from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from ..models import Calendario, Menu
from ..forms import CalendarioForm, MenuFormset


@login_required
def inicio_calendario(request):
    return render(request, 'calendario/inicio.html')

@login_required
def lista_calendarios(request):
    calendarios = Calendario.objects.all()
    return render(request, 'calendario/lista_calendarios.html', {'calendarios' : calendarios})

@login_required
def crear_calendario(request):
    if request.method == 'POST':
        form = CalendarioForm(request.POST)

        if form.is_valid():
            form.save()

    else:
        form = CalendarioForm()

    return render(request, 'calendario/crear_calendario.html', {'form': form})

@login_required
def editar_calendario(request, pk):
    calendario = get_object_or_404(Calendario, pk=pk)
    menus = calendario.menus.all()

    form = CalendarioForm(instance=calendario)

    if request.method == 'POST':

        # Guardar
        if request.POST.get("accion") == "guardar":
            form = CalendarioForm(request.POST, instance=calendario)

            if form.is_valid():
                calendario = form.save()
                return redirect('lista_calendarios')

        # Borrar
        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_calendario', pk=pk)

    else:
        form = CalendarioForm(instance=calendario)

    return render(request, 'calendario/editar_calendario.html', {'form': form, 'calendario': calendario, 'menus': menus})

@login_required
def borrar_calendario(request, pk):
    calendario = get_object_or_404(Calendario, pk=pk)

    if request.method == "POST":
        calendario.delete()
        return redirect('lista_calendarios')

    return render(request, 'core/confirmar_borrado.html', {'objeto': calendario})

'''
@login_required
def crear_relacion_menu(request, calendario_pk):

    calendario = get_object_or_404(Calendario, pk=calendario_pk)

    formset = MenuFormset()

    if request.method == 'POST':
        formset = MenuFormset(request.POST, instance=calendario)

        if formset.is_valid():
            formset.save()
            return redirect('editar_calendario', pk=calendario.pk)

    return render(request, 'calendario/crear_relacion_menu.html', {'formset': formset, 'calendario' : calendario})

@login_required
def borrar_relacion_menu(request, calendario_pk, menu_pk):
    menu = get_object_or_404(Menu, pk=menu_pk)

    if request.method == 'POST':
        menu.delete()
        return redirect('editar_calendario', pk=calendario_pk)

    return render(request, 'core/confirmar_borrado.html', {'objeto': menu})
'''
