import logging
from datetime import date
from calendario.models import Calendario, TipoReceta, Menu
from recetas.models import Receta

def poblar_BBDD(db):
    """
    Esta función crea datos de prueba para los test.
    Debe ser invocada dentro de cada test.
    """
    logger = logging.getLogger(__name__)


    # Crear calendario
    calendario = Calendario.objects.create(
        nombre = 'CalendarioTest',
        descripcion = 'Calendario para pruebas',
        fecha_inicio = date(2025, 1, 1),
        fecha_fin = date(2025, 12, 31)
    )
    calendario.save()


    # Crear tipos de receta
    tipo_desayuno = TipoReceta.objects.create(
        nombre = 'Desayuno',
        orden = 1
    )
    tipo_desayuno.save()

    tipo_comida = TipoReceta.objects.create(
        nombre = 'Comida',
        orden = 2
    )
    tipo_comida.save()

    tipo_cena = TipoReceta.objects.create(
        nombre = 'Cena',
        orden = 3
    )
    tipo_cena.save()


    # Crear recetas
    tostada = Receta.objects.create(
        nombre="Tostada con aceita",
        descripcion="La clásica tostada de toda la vida",
        tiempo_preparacion=5,
        instrucciones="Tostar el pan y aderezar con aceite."
    )
    tostada.save()

    sopa_fideos = Receta.objects.create(
        nombre="Sopa de fideos",
        descripcion="Sopa de sobre con fideos",
        tiempo_preparacion=10,
        instrucciones="Hervir agua y verter contenido del sobre."
    )
    sopa_fideos.save()

    huevo_frito = Receta.objects.create(
        nombre="Huevo frito",
        descripcion="Huevo frito clásico",
        tiempo_preparacion=10,
        instrucciones="Freir el huevo en poco aceite."
    )
    huevo_frito.save()

    tarta_manzana = Receta.objects.create(
        nombre="Tarta de Manzana",
        descripcion="Deliciosa tarta de manzana casera",
        tiempo_preparacion=60,
        instrucciones="Mezclar ingredientes y hornear."
    )
    tarta_manzana.save()


    # Crear una entrada de menú
    desayuno = Menu.objects.create(
        receta = tostada,
        tipo_receta = tipo_desayuno,
        fecha = date(2025, 11, 18)
    )
    desayuno.save()

    logger.info(" -- Se han creado los datos de prueba --")
