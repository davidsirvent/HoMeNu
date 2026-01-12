import logging
from recetas.models import UnidadMedida
from recetas.models import Ingrediente
from recetas.models import Receta
from recetas.models import IngredientesRecetas

def test_model_basico_recetas(db):
    logger = logging.getLogger(__name__)

    # Crear una unidad de medida
    unidad = UnidadMedida.objects.create(nombre="Gramo", abreviatura="gr")
    logger.info(f"UnidadMedida creada: {unidad}")
    assert unidad.id is not None
    unidad.save()

    # Crear un ingrediente
    ingrediente = Ingrediente.objects.create(nombre="Azúcar")
    logger.info(f"Ingrediente creado: {ingrediente}")
    assert ingrediente.id is not None
    ingrediente.save()

    # Crear una receta
    receta = Receta.objects.create(
        nombre="Tarta de Manzana",
        descripcion="Deliciosa tarta de manzana casera",
        tiempo_preparacion=60,
        comensales=4,
        instrucciones="Mezclar ingredientes y hornear."
    )
    logger.info(f"Receta creada: {receta}")
    assert receta.id is not None
    receta.save()

    # Asociar ingrediente a la receta con cantidad
    ingredientes_receta = IngredientesRecetas.objects.create(
        receta=receta,
        ingrediente=ingrediente,
        cantidad=200.0,
        unidad_medida=unidad
    )
    logger.info(f"IngredientesRecetas creada: {ingredientes_receta}")
    assert ingredientes_receta.id is not None
    ingredientes_receta.save()

