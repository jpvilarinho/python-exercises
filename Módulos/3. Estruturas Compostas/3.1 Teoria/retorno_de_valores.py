"""
retorno_de_valores.py

Este arquivo demonstra o uso de funções com retorno em Python.

Conteúdo abordado:

- Como uma função pode devolver um valor usando return
- Como armazenar o retorno em variáveis
- Como usar parâmetros com valores padrão
- Diferença entre imprimir dentro da função e retornar o resultado
"""


def somar(a: int = 0, b: int = 0, c: int = 0) -> int:
    """
    Soma até três valores e retorna o resultado.

    :param a: primeiro valor
    :param b: segundo valor
    :param c: terceiro valor (opcional)
    :return: soma dos valores
    """
    return a + b + c


def main() -> None:
    r1 = somar(3, 2, 5)
    r2 = somar(1, 7)
    r3 = somar(4)

    print(somar(3, 2, 5))
    print(f"As somas deram {r1}, {r2} e {r3}")


if __name__ == "__main__":
    main()
