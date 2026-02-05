"""
funcoes_parte_1.py

Introdução didática às funções em Python.

Este arquivo reúne exemplos para aprender:
- Por que funções evitam repetição de código (DRY)
- Como criar funções simples e reutilizáveis
- Como passar parâmetros posicionais e nomeados (keyword arguments)
- Como usar *args para receber quantidade variável de argumentos
- Como funções podem modificar listas (mutabilidade / passagem por referência)
"""

LINHA = "-" * 30


def lin() -> None:
    """Imprime uma linha separadora padrão."""
    print(LINHA)


def exemplo_sem_funcao() -> None:
    """Exemplo repetitivo (sem funções): muita duplicação."""
    print("       CURSO EM VÍDEO     ")
    print(LINHA)
    print(LINHA)
    print("       APRENDA PYTHON     ")
    print(LINHA)
    print(LINHA)
    print("       GUSTAVO GUANABARA     ")
    print(LINHA)


def exemplo_com_lin() -> None:
    """Exemplo usando função lin() para evitar repetição."""
    lin()
    print("        CURSO EM VÍDEO     ")
    print("        APRENDA PYTHON     ")
    print("        GUSTAVO GUANABARA     ")
    lin()


def titulo(txt: str) -> None:
    """Imprime um título com linhas antes e depois."""
    lin()
    print(txt)
    lin()


def exemplo_titulo() -> None:
    """Demonstra a função titulo(txt)."""
    titulo("     CURSO EM VÍDEO          ")
    titulo("     PYTHON É MUITO BOM!     ")
    titulo("            oi               ")


def exemplo_soma_sem_funcao() -> None:
    """Exemplo repetitivo de soma (sem função)."""
    a = 4
    b = 5
    print(a + b)

    a = 8
    b = 9
    print(a + b)

    a = 2
    b = 1
    print(a + b)


def soma(a: int, b: int) -> None:
    """
    Soma dois valores e imprime o resultado.

    :param a: primeiro número
    :param b: segundo número
    """
    print(f"A = {a} e B = {b}")
    s = a + b
    print(f"A soma A + B = {s}")


def exemplo_soma_com_funcao() -> None:
    """Demonstra chamadas de função com argumentos posicionais e nomeados."""
    soma(4, 5)
    soma(8, 9)
    soma(2, 1)
    soma(4, 1)
    soma(7, 2)

    # argumentos nomeados (keyword arguments)
    soma(a=4, b=5)
    soma(b=4, a=5)

    # Observação didática:
    # soma(3, 9, 5) -> daria erro, pois soma() recebe só 2 parâmetros.


def contador(*num: int) -> None:
    """
    Recebe uma quantidade variável de números (*args) e mostra informações.

    *num chega como uma TUPLA.
    """
    tam = len(num)
    print(f"Recebi os valores {num} e são no total {tam} números")


def contador_imprimindo(*num: int) -> None:
    """Variante do contador: imprime os valores um por um."""
    for valor in num:
        print(valor, end=" ")
    print("FIM")


def exemplo_args() -> None:
    """Demonstra funções com *args."""
    contador(8, 0)
    contador(2, 1, 7)
    contador(4, 4, 7, 6, 2)

    contador_imprimindo(8, 0)
    contador_imprimindo(2, 1, 7)
    contador_imprimindo(4, 4, 7, 6, 2)


def dobra(lst: list[int]) -> None:
    """
    Dobra os valores de uma lista.

    Importante:
    listas são mutáveis, então a função altera a lista ORIGINAL.
    """
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1


def exemplo_lista_mutavel() -> None:
    """Demonstra mutabilidade de listas ao passar para função."""
    valores = [6, 3, 9, 1, 0, 2]
    dobra(valores)
    print(valores)


def soma_varios(*valores: int) -> None:
    """Soma vários valores usando *args."""
    s = 0
    for num in valores:
        s += num
    print(f"Somando os valores {valores} temos {s}")


def exemplo_soma_varios() -> None:
    """Demonstra soma com quantidade variável de argumentos."""
    soma_varios(5, 2)
    soma_varios(3, 9, 5)


def main() -> None:
    print("\n=== Exemplo sem função (repetição) ===")
    exemplo_sem_funcao()

    print("\n=== Exemplo com função lin() ===")
    exemplo_com_lin()

    print("\n=== Exemplo com titulo(txt) ===")
    exemplo_titulo()

    print("\n=== Soma sem função (repetição) ===")
    exemplo_soma_sem_funcao()

    print("\n=== Soma com função ===")
    exemplo_soma_com_funcao()

    print("\n=== *args (contador) ===")
    exemplo_args()

    print("\n=== Lista mutável (dobra) ===")
    exemplo_lista_mutavel()

    print("\n=== Soma com *args ===")
    exemplo_soma_varios()


if __name__ == "__main__":
    main()
