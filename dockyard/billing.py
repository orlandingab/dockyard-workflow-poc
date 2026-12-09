"""Formatação de quantias em centavos."""


def cents_to_label(cents: int) -> str:
    """Retorna o valor com duas casas decimais."""
    whole, fractional = divmod(cents, 100)
    return f"{whole}.{fractional:02d}"
