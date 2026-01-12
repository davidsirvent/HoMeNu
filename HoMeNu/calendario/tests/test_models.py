import logging
from datetime import date
from calendario.models import Calendario, TipoReceta, Menu
from recetas.models import Receta

from .fake_data import poblar_BBDD

def test_models_basico_calendario(db):
    logger = logging.getLogger(__name__)

    # Crear calendario
    calendario = Calendario.objects.create(
        nombre = 'CalendarioTest',
        descripcion = 'Calendario para pruebas',
        fecha_inicio = date(2025, 1, 1),
        fecha_fin = date(2025, 12, 31)
    )
    logger.info(f"Calendario creado: {calendario}")
    assert calendario.id is not None
    calendario.save()

    # Crear tipo de receta
    tipo_receta = TipoReceta.objects.create(
        nombre = 'Almuerzo',
        orden = 2
    )
    logger.info(f"Tipo de Receta creada: {tipo_receta}")
    assert tipo_receta.id is not None
    tipo_receta.save()

    # Crear una receta
    receta = Receta.objects.create(
        nombre="Tarta de Manzana",
        descripcion="Deliciosa tarta de manzana casera",
        tiempo_preparacion=60,
        instrucciones="Mezclar ingredientes y hornear."
    )
    logger.info(f"Receta creada: {receta}")
    assert receta.id is not None
    receta.save()

    # Crear una entrada de menú
    menu = Menu.objects.create(
        receta = receta,
        tipo_receta = tipo_receta,
        fecha = date(2025, 11, 18)
    )
    logger.info(f"Entrada de menú creada: {menu}")
    assert menu.id is not None
    menu.save()


def test_fake_data(db):
    poblar_BBDD(db=db)
