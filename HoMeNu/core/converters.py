from datetime import date

class DateConverter:
    """
    Convierte fechas en formato ISO (YYYY-MM-DD) a datetime.date
    """

    # Validación estricta (meses 01-12, días 01-31)
    regex = (
        r"\d{4}-"
        r"(0[1-9]|1[0-2])-"
        r"(0[1-9]|[12][0-9]|3[01])"
    )

    def to_python(self, value: str) -> date:
        try:
            return date.fromisoformat(value)
        except ValueError:
            raise ValueError(f"Fecha inválida: {value}")

    def to_url(self, value) -> str:
        if isinstance(value, date):
            return value.isoformat()

        raise ValueError("El valor debe ser una instancia de datetime.date")
