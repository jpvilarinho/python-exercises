# moeda.py
from __future__ import annotations


def aumentar(preco: float, taxa: float = 10) -> float:
    """Aumenta o preço em uma taxa percentual (padrão 10%)."""
    return preco + (preco * taxa / 100)


def diminuir(preco: float, taxa: float = 13) -> float:
    """Diminui o preço em uma taxa percentual (padrão 13%)."""
    return preco - (preco * taxa / 100)


def dobro(preco: float) -> float:
    """Retorna o dobro do preço."""
    return preco * 2


def metade(preco: float) -> float:
    """Retorna a metade do preço."""
    return preco / 2


def moeda(preco: float = 0.0, simbolo: str = "R$") -> str:
    """
    Formata um número como moeda.

    Ex.: 10 -> 'R$10,00'
    """
    return f"{simbolo}{preco:>.2f}".replace(".", ",")
