def aumentar(preco: float = 0.0, taxa: float = 0.0, formato: bool = False) -> float | str:
    res = preco + (preco * taxa / 100)
    return res if not formato else moeda(res)


def diminuir(preco: float = 0.0, taxa: float = 0.0, formato: bool = False) -> float | str:
    res = preco - (preco * taxa / 100)
    return res if not formato else moeda(res)


def dobro(preco: float = 0.0, formato: bool = False) -> float | str:
    res = preco * 2
    return res if not formato else moeda(res)


def metade(preco: float = 0.0, formato: bool = False) -> float | str:
    res = preco / 2
    return res if not formato else moeda(res)


def moeda(preco: float = 0.0, simbolo: str = 'R$') -> str:
    return f'{simbolo}{preco:>.2f}'.replace('.', ',')


def resumo(preco: float = 0.0, taxa_aum: float = 0.0, taxa_desc: float = 0.0) -> None:
    print('-' * 30)
    print('RESUMO DE VALORES'.center(30))
    print('-' * 30)
    print(f'Preço analisado: \t\t{moeda(preco)}')
    print(f'Com {taxa_aum}% de aumento: \t{aumentar(preco, taxa_aum, True)}')
    print(f'Com {taxa_desc}% de desconto: \t{diminuir(preco, taxa_desc, True)}')
    print(f'Dobro do preço: \t\t{dobro(preco, True)}')
    print(f'Metade do preço: \t\t{metade(preco, True)}')
