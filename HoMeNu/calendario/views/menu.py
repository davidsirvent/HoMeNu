from collections import defaultdict
from datetime import datetime, timedelta
from django.db.models import Case, When, Value, IntegerField
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from ..models import Menu, Calendario
from ..forms import MenuForm, MenuFormset

@login_required
def crear_menu(request, calendario_pk, fecha):

    calendario = get_object_or_404(Calendario, pk=calendario_pk)

    formset = MenuFormset(initial=[{
        'fecha': fecha
    }])

    if request.method == 'POST':
        formset = MenuFormset(request.POST, instance=calendario)

        if formset.is_valid():
            formset.save()
            return redirect('menu_diario', fecha=fecha)

    return render(request, 'calendario/crear_menu.html', {'formset': formset, 'calendario' : calendario, 'fecha': fecha})

@login_required
def editar_menu(request, menu_pk):

    menu = get_object_or_404(Menu, pk=menu_pk)
    form = MenuForm(instance=menu)

    if request.method == 'POST':

        if request.POST.get("accion") == "guardar":
            form = MenuForm(request.POST, instance=menu)

            if form.is_valid():
                form.save()
                return redirect('menu_diario', fecha=menu.fecha)

        elif request.POST.get("accion") == "borrar":
            return redirect('borrar_menu', menu_pk=menu.pk)

    return render(request, 'calendario/editar_menu.html', {'form': form, 'fecha': menu.fecha})

@login_required
def borrar_menu(request, menu_pk):
    menu = get_object_or_404(Menu, pk=menu_pk)

    if request.method == 'POST':
        menu.delete()
        return redirect('menu_diario', fecha=menu.fecha)

    return render(request, 'core/confirmar_borrado.html', {'objeto': menu})

@login_required
def menu_diario(request, fecha):

    # TODO: DEBUG, cuando el perfil de usuario esté completo obtener el calendario activo del usuario.
    calendario = Calendario.objects.filter(nombre="2026").first()
    # FIN CODIGO DEBUG.

    if request.method == 'POST':
        fecha_raw = request.POST.get("fecha")
        if fecha_raw:
            fecha = datetime.strptime(fecha_raw, "%Y-%m-%d").date()

            if request.POST.get("accion") == "anterior":
                fecha = fecha - timedelta(days=1)

            elif request.POST.get("accion") == "siguiente":
                fecha = fecha + timedelta(days=1)

        return redirect('menu_diario', fecha=fecha)

    menus = (
        Menu.objects
        .select_related("receta", "tipo_receta", "etiqueta_receta")
        .filter(fecha=fecha)
        .order_by(
            "fecha",
            "tipo_receta__orden",
            Case(
                When(etiqueta_receta__isnull=True, then=Value(0)),
                default=Value(1),
                output_field=IntegerField(),
            ),
            "etiqueta_receta__orden",
            "receta__nombre"
        )
    )


    data = defaultdict(
        lambda: defaultdict(
                lambda: defaultdict(list)
        )
    )



    for menu in menus:
        fecha = menu.fecha
        tipo = menu.tipo_receta
        etiqueta = menu.etiqueta_receta # puede ser None
        receta = menu.receta
        linea = {'receta': menu.receta, 'menu_pk': menu.pk}

        data[fecha][tipo][etiqueta].append(linea)

    # TODO: refactorizar dictify a core.
    def dictify(d):
        if isinstance(d, dict):
            return {k: dictify(v) for k, v in d.items()}
        return d

    datos = {
        "fecha_solicitada": fecha,
        "calendario": calendario,
        "listado_menus": dictify(data)
    }

    return render(request, "calendario/menu_diario.html", datos)

@login_required
def menu_hoy(request):

    fecha = datetime.now().date()
    return redirect('menu_diario', fecha=fecha)
