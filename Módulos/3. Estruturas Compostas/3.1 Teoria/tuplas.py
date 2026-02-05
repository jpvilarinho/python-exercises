"""
tuplas.py

Introdução didática a TUPLAS em Python.

Conteúdo abordado:

- Tuplas são IMUTÁVEIS (não dá para alterar itens)
- Como acessar itens por índice (positivo e negativo)
- Como fazer fatiamento (slices)
- len() e sorted()
- Como percorrer tuplas (for, range, enumerate)
- Como concatenar tuplas
- count() e index()
- Observações sobre del em variáveis
"""


# Constantes para exemplos
LANCHE = ("Hambúrguer", "Suco", "Pizza", "Pudim")


def exemplo_print_basico() -> None:
    """Imprime a tupla completa."""
    print("Tupla completa:", LANCHE)


def exemplo_indices() -> None:
    """Mostra acessos por índice (normal e negativo)."""
    print("LANCHE[1] =", LANCHE[1])    # Suco
    print("LANCHE[3] =", LANCHE[3])    # Pudim
    print("LANCHE[-2] =", LANCHE[-2])  # Pizza (penúltimo)


def exemplo_fatiamento() -> None:
    """Mostra slices (fatiamentos) comuns."""
    print("LANCHE[1:3] =", LANCHE[1:3])   # do índice 1 até o 2
    print("LANCHE[2:]  =", LANCHE[2:])    # do índice 2 até o fim
    print("LANCHE[:2]  =", LANCHE[:2])    # do começo até o 1
    print("LANCHE[-2:] =", LANCHE[-2:])   # últimos 2 itens
    print("LANCHE[-3:] =", LANCHE[-3:])   # últimos 3 itens


def exemplo_imutabilidade() -> None:
    """
    Tuplas são imutáveis.

    Aqui demonstra-se o conceito sem escrever uma linha como erro intencional.
    """
    print("Tuplas são imutáveis: não dá para fazer LANCHE[1] = 'Refrigerante'.")
    print("Se você tentar, ocorre TypeError em tempo de execução.")


def exemplo_len_sorted() -> None:
    """len() dá o tamanho; sorted() devolve uma LISTA ordenada."""
    print("len(LANCHE) =", len(LANCHE))
    print("sorted(LANCHE) =", sorted(LANCHE))


def exemplo_loops() -> None:
    """Demonstra diferentes formas de percorrer uma tupla."""
    print("\nfor item in tupla:")
    for comida in LANCHE:
        print(f"Eu vou comer {comida}")

    print("\nfor i in range(len(tupla)):")
    for i in range(len(LANCHE)):
        print(f"Eu vou comer {LANCHE[i]} na posição {i}")

    print("\nenumerate(tupla):")
    for pos, comida in enumerate(LANCHE):
        print(f"Eu vou comer {comida} na posição {pos}")


def exemplo_concatenacao_count_index() -> None:
    """Mostra concatenação de tuplas e usos de count() e index()."""
    a = (2, 5, 4)
    b = (5, 8, 1, 2)

    c1 = a + b
    c2 = b + a

    print("a =", a)
    print("b =", b)
    print("a + b =", c1)
    print("b + a =", c2)

    print("len(a + b) =", len(c1))
    print("(a + b).count(5) =", c1.count(5))
    print("(a + b).count(4) =", c1.count(4))

    # index() retorna a primeira posição onde o valor aparece.
    # Se não existir, levanta ValueError.
    print("(a + b).index(8) =", c1.index(8))
    print("(a + b).index(2) =", c1.index(2))

    # index(valor, inicio) começa a busca a partir de um índice.
    # Aqui, em c2 = (5, 8, 1, 2, 2, 5, 4)
    # O valor 2 aparece em 3 e 4. Se começarmos do índice 4, pega o segundo 2.
    print("(b + a).index(2, 4) =", c2.index(2, 4))


def exemplo_tupla_com_dados() -> None:
    """Tuplas podem guardar dados de tipos diferentes."""
    pessoa = ("João", 28, "M", 82.5)
    print("pessoa =", pessoa)
    print("Nome =", pessoa[0])
    print("Idade =", pessoa[1])


def main() -> None:
    print("\n=== print básico ===")
    exemplo_print_basico()

    print("\n=== índices ===")
    exemplo_indices()

    print("\n=== fatiamento ===")
    exemplo_fatiamento()

    print("\n=== imutabilidade ===")
    exemplo_imutabilidade()

    print("\n=== len() e sorted() ===")
    exemplo_len_sorted()

    print("\n=== loops ===")
    exemplo_loops()

    print("\n=== concatenação / count() / index() ===")
    exemplo_concatenacao_count_index()

    print("\n=== tupla com dados mistos ===")
    exemplo_tupla_com_dados()

    print("\nComi pra caramba!")


if __name__ == "__main__":
    main()
