"""Normalização de referências de envio."""

import re


def normalize_reference(value: str) -> str:
    """Remove espaços nas pontas e converte letras ASCII para maiúsculas.

    Aceita letras ASCII, dígitos de 0 a 9 e hífens. Referências vazias ou
    com outros caracteres geram ValueError.
    """
    reference = value.strip()
    if re.fullmatch(r"[A-Za-z0-9-]+", reference) is None:
        raise ValueError("Referência de envio vazia ou inválida")
    return reference.upper()
