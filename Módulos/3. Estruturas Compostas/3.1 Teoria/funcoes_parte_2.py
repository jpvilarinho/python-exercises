"""
funcoes_parte_2.py

Parte 2 de funções em Python.

Conceitos praticados neste arquivo:
- Funções com retorno (return)
- Parâmetros com valor padrão (default)
- Reutilização de funções e armazenamento do retorno em variáveis
- Função booleana (retorna True/False) para checar se um número é par
"""


def fatorial(num: int = 1) -> int:
    """
    Calcula o fatorial de um número.

    :param num: número para calcular o fatorial (padrão = 1)
    :return: fatorial de num
    """
    f = 1
    for c in range(num, 0, -1):
        f *= c
    return f


def eh_par(n: int = 0) -> bool:
    """
    Verifica se um número é par.

    :param n: número a ser verificado (padrão = 0)
    :return: True se for par, False se for ímpar
    """
    return n % 2 == 0


def exemplo_fatorial_com_input() -> None:
    """Exemplo interativo: lê um número e mostra seu fatorial."""
    n = int(input("Digite um número: "))
    print(f"O fatorial de {n} é igual a {fatorial(n)}")


def exemplo_fatorial_em_variaveis() -> None:
    """Exemplo: guarda retornos em variáveis."""
    f1 = fatorial(5)
    f2 = fatorial(4)
    f3 = fatorial()  # usa o valor padrão (1)
    print(f"Os resultados são: {f1}, {f2} e {f3}")


def exemplo_par_ou_impar() -> None:
    """Exemplo interativo: lê um número e informa se é par."""
    num = int(input("Digite um número: "))
    if eh_par(num):
        print("É par!")
    else:
        print("Não é par!")


def main() -> None:
    print("\n=== fatorial (retorno em variáveis) ===")
    exemplo_fatorial_em_variaveis()

    # Exemplos interativos (com input). Ativar quando desejado:
    # print("\n=== fatorial (com input) ===")
    # exemplo_fatorial_com_input()
    #
    # print("\n=== par ou ímpar (com input) ===")
    # exemplo_par_ou_impar()


if __name__ == "__main__":
    main()
