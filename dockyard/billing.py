"""Formatação de quantias em centavos."""


def cents_to_label(cents: int) -> str:
    """Retorna o valor com duas casas decimais."""
    sign = "-" if cents < 0 else ""
    whole, fractional = divmod(abs(cents), 100)
    return f"{sign}{whole}.{fractional:02d}"
