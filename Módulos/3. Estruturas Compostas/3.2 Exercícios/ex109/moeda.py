from __future__ import annotations


def moeda(preco: float = 0.0, simbolo: str = "R$") -> str:
    """Formata um número como moeda. Ex.: 10 -> 'R$10,00'."""
    return f"{simbolo}{preco:>.2f}".replace(".", ",")


def aumentar(preco: float = 0.0, taxa: float = 10, formato: bool = False):
    """Aumenta o preço em taxa (%) e opcionalmente formata em moeda."""
    res = preco + (preco * taxa / 100)
    return moeda(res) if formato else res


def diminuir(preco: float = 0.0, taxa: float = 13, formato: bool = False):
    """Diminui o preço em taxa (%) e opcionalmente formata em moeda."""
    res = preco - (preco * taxa / 100)
    return moeda(res) if formato else res


def dobro(preco: float = 0.0, formato: bool = False):
    """Retorna o dobro do preço e opcionalmente formata em moeda."""
    res = preco * 2
    return moeda(res) if formato else res


def metade(preco: float = 0.0, formato: bool = False):
    """Retorna a metade do preço e opcionalmente formata em moeda."""
    res = preco / 2
    return moeda(res) if formato else res
