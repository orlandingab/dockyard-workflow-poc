"""Formatação de etiquetas de prateleira."""


def shelf_label(aisle: int, bin_number: int) -> str:
    """Retorna a etiqueta Axx-Bxx para corredor e compartimento de 1 a 99."""
    if not 1 <= aisle <= 99:
        raise ValueError("aisle deve estar entre 1 e 99")
    if not 1 <= bin_number <= 99:
        raise ValueError("bin_number deve estar entre 1 e 99")
    return f"A{aisle:02d}-B{bin_number:02d}"
