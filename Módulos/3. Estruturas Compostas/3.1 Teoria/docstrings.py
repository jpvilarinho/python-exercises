"""
docstrings_e_funcoes.py

Este arquivo demonstra conceitos básicos sobre funções em Python e o uso de docstrings.

- Como criar funções com parâmetros
- Como documentar funções usando docstrings
- Como utilizar parâmetros opcionais (valores padrão)
- Como exibir a documentação de uma função usando __doc__
- Como organizar a execução do código com a função main()

Funções apresentadas:

- contador(): realiza uma contagem com início, fim e passo
- somar_tres(): soma três valores obrigatórios
- somar_com_opcional(): soma dois ou três valores, usando parâmetro opcional
"""

def contador(i, f, p):
    """
    Faz uma contagem e mostra na tela.

    :param i: Início da contagem
    :param f: Fim da contagem
    :param p: Intervalo da contagem
    :return: None
    """
    c = i
    while c <= f:
        print(c, end=" ")
        c += p
    print("\nFim do programa!")


def somar_tres(a, b, c):
    """
    Faz a soma de três valores e mostra o resultado na tela.

    :param a: Primeiro valor
    :param b: Segundo valor
    :param c: Terceiro valor
    :return: None
    """
    s = a + b + c
    print(f"A soma vale {s}")


def somar_com_opcional(a, b, c=0):
    """
    Faz a soma de dois ou três valores e mostra o resultado.

    :param a: Primeiro valor
    :param b: Segundo valor
    :param c: Terceiro valor (opcional)
    :return: None
    """
    s = a + b + c
    print(f"A soma vale {s}")


def main():
    print("\n=== contador ===")
    contador(2, 10, 2)
    contador(0, 100, 10)

    print("\n=== help(contador) ===")
    print(contador.__doc__)

    print("\n=== somar_tres ===")
    somar_tres(1, 2, 3)

    print("\n=== somar_com_opcional ===")
    somar_com_opcional(1, 2, 3)
    somar_com_opcional(3, 4)


if __name__ == "__main__":
    main()
