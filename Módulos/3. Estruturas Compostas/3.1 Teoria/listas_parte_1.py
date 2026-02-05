"""
listas_parte_1.py

Introdução didática a LISTAS em Python.

Você vai ver aqui:
- Diferença entre tuplas (imutáveis) e listas (mutáveis)
- Operações comuns: alterar item, append, sort, insert, pop, remove
- Verificação com "in"
- Percorrer lista com for e enumerate
- Montar lista a partir de inputs
- Diferença entre atribuição por referência e cópia (fatiamento [:])
"""


def exemplo_tupla_nao_muda() -> None:
    """
    Tuplas são IMUTÁVEIS.
    Se tentar mudar um item, ocorre erro.
    """
    num = (2, 5, 9, 1)
    print(num)


def exemplo_lista_muda() -> None:
    """Listas são MUTÁVEIS: dá para alterar um item."""
    num = [2, 5, 9, 1]
    num[2] = 3
    print(num)


def exemplo_append() -> None:
    """append() adiciona um novo item no final da lista."""
    num = [2, 5, 9, 1]
    num[2] = 3
    num.append(7)
    print(num)


def exemplo_sort() -> None:
    """sort() ordena a lista; reverse=True ordena do maior para o menor."""
    num = [2, 5, 9, 1]
    num[2] = 3
    num.append(7)

    num.sort()
    print(num)

    num.sort(reverse=True)
    print(num)
    print(f"Essa lista tem {len(num)} elementos")


def exemplo_insert() -> None:
    """insert(pos, valor) insere um valor em uma posição específica."""
    num = [2, 5, 9, 1]
    num[2] = 3
    num.append(7)
    num.sort(reverse=True)

    num.insert(2, 0)  # coloca 0 na posição 2
    print(num)
    print(f"Essa lista tem {len(num)} elementos")


def exemplo_pop() -> None:
    """
    pop() remove e retorna o último item.
    pop(indice) remove e retorna o item do índice indicado.
    """
    num = [2, 5, 9, 1]
    num[2] = 3
    num.append(7)
    num.sort(reverse=True)
    num.insert(2, 0)

    num.pop()  # remove o último
    print(num)

    num.pop(2)  # remove o índice 2
    print(num)

    print(f"Essa lista tem {len(num)} elementos")


def exemplo_remove() -> None:
    """
    remove(valor) remove a PRIMEIRA ocorrência do valor.
    Se o valor não existir, dá erro (ValueError), por isso usamos 'in' antes.
    """
    num = [2, 5, 9, 1]
    num[2] = 3
    num.append(7)
    num.sort(reverse=True)
    num.insert(2, 2)

    if 4 in num:
        num.remove(4)
    else:
        print("Esse número não foi encontrado!")

    if 5 in num:
        num.remove(5)
    else:
        print("Esse número não foi encontrado!")

    print(num)
    print(f"Essa lista tem {len(num)} elementos")


def exemplo_for_simples() -> None:
    """Percorrendo lista com for simples."""
    valores = [5, 9, 4]
    for v in valores:
        print(f"{v}...", end="")
    print()


def exemplo_enumerate() -> None:
    """enumerate() devolve índice e valor ao mesmo tempo."""
    valores = [5, 9, 4]
    for c, v in enumerate(valores):
        print(f"Na posição {c}, encontrei o valor {v}!")
    print("Cheguei ao final da lista.")


def exemplo_lista_com_input() -> None:
    """Cria uma lista lendo valores do usuário."""
    valores = []
    for _ in range(0, 5):
        valores.append(int(input("Digite um valor: ")))

    for c, v in enumerate(valores):
        print(f"Na posição {c}, encontrei o valor {v}!")
    print("Cheguei ao final da lista.")


def exemplo_referencia_vs_copia() -> None:
    """
    Demonstra a diferença entre:
    - b = a  (b aponta para a MESMA lista de a)
    - b = a[:] (b vira uma CÓPIA independente)
    """
    a = [2, 3, 4, 7]
    b = a  # referência (mesmo objeto)
    print(f"Lista A: {a}")
    print(f"Lista B: {b}")

    b[2] = 8
    print("\nApós b[2] = 8 (referência):")
    print(f"Lista A: {a}")
    print(f"Lista B: {b}")

    a = [2, 3, 4, 7]
    b = a[:]  # cópia
    b[2] = 8
    print("\nApós b = a[:] e b[2] = 8 (cópia):")
    print(f"Lista A: {a}")
    print(f"Lista B: {b}")


def main() -> None:
    print("\n=== Tupla (imutável) ===")
    exemplo_tupla_nao_muda()

    print("\n=== Lista (mutável) ===")
    exemplo_lista_muda()

    print("\n=== append() ===")
    exemplo_append()

    print("\n=== sort() ===")
    exemplo_sort()

    print("\n=== insert() ===")
    exemplo_insert()

    print("\n=== pop() ===")
    exemplo_pop()

    print("\n=== remove() + in ===")
    exemplo_remove()

    print("\n=== for simples ===")
    exemplo_for_simples()

    print("\n=== enumerate() ===")
    exemplo_enumerate()

    print("\n=== referência vs cópia ===")
    exemplo_referencia_vs_copia()

    # Exemplo interativo (com input). Ative quando quiser:
    # print("\n=== lista com input ===")
    # exemplo_lista_com_input()


if __name__ == "__main__":
    main()
