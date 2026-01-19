import bleach

# Etiquetas HTML permitidas
ALLOWED_TAGS = [
    'p', 'b', 'i', 'u', 'strong', 'em',
    'ul', 'ol', 'li',
    'a', 'br',
    'h1', 'h2', 'h3',
    'img',
]

# Atributos permitidos por etiqueta
ALLOWED_ATTRIBUTES = {
    'a': ['href', 'title', 'target'],
    'img': ['src', 'alt', 'width', 'height'],
}

# Función helper para sanitizar
def clean_html(html: str) -> str:
    return bleach.clean(
        html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        strip=True,  # elimina etiquetas no permitidas
    )
