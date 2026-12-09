"""Validação de etiquetas."""


def invalid_label_reason(value: str) -> str | None:
    """Retorna o motivo da invalidez da etiqueta, se houver."""
    label = value.strip()
    if not label:
        return "empty"
    if len(label) > 16:
        return "too_long"
    return None
