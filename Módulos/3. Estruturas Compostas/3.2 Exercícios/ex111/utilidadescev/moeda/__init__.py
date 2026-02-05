from typing import Union

Number = Union[int, float]

def aumentar(preco: Number = 0.0, taxa: Number = 0.0, formato: bool = False) -> Number | str:
    res = float(preco) + (float(preco) * float(taxa) / 100)
    return res if not formato else moeda(res)


def diminuir(preco: Number = 0.0, taxa: Number = 0.0, formato: bool = False) -> Number | str:
    res = float(preco) - (float(preco) * float(taxa) / 100)
    return res if not formato else moeda(res)


def dobro(preco: Number = 0.0, formato: bool = False) -> Number | str:
    res = float(preco) * 2
    return res if not formato else moeda(res)


def metade(preco: Number = 0.0, formato: bool = False) -> Number | str:
    res = float(preco) / 2
    return res if not formato else moeda(res)


def moeda(preco: Number = 0.0, simbolo: str = 'R$') -> str:
    return f'{simbolo}{float(preco):>.2f}'.replace('.', ',')


def resumo(preco: Number = 0.0, taxa_aum: Number = 0.0, taxa_desc: Number = 0.0) -> None:
    print('-' * 30)
    print('RESUMO DE VALORES'.center(30))
    print('-' * 30)
    print(f'Preço analisado: \t\t{moeda(preco)}')
    print(f'Com {taxa_aum}% de aumento: \t{aumentar(preco, taxa_aum, True)}')
    print(f'Com {taxa_desc}% de desconto: \t{diminuir(preco, taxa_desc, True)}')
    print(f'Dobro do preço: \t\t{dobro(preco, True)}')
    print(f'Metade do preço: \t\t{metade(preco, True)}')
