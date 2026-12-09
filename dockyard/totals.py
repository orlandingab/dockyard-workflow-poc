"""Soma de quantias em centavos."""

from collections.abc import Iterable


def sum_cents(amounts: Iterable[int]) -> int:
    """Retorna a soma em centavos, ou zero se o iterável for vazio."""
    return sum(amounts)
