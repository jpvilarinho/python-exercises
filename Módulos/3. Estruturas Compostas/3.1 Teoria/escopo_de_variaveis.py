"""
escopo_variaveis.py

Este arquivo demonstra o conceito de escopo de variáveis em Python.

Aqui você aprende:

- Diferença entre escopo global e escopo local
- Como variáveis funcionam dentro e fora de funções
- Como parâmetros são passados para funções
- O efeito da palavra-chave global
"""


def exemplo_escopo_simples():
    """
    Mostra que variáveis criadas dentro da função
    não existem fora dela.
    """

    def teste():
        x = 8
        print(f"Na função teste, x vale {x}")

    n = 2
    print(f"No programa principal, n vale {n}")
    teste()

    # Se tentar usar x aqui fora, dará erro:
    # print(x)


def exemplo_global_vs_local():
    """
    Demonstra variável local versus global.
    """

    def funcao():
        n1 = 4
        print(f"N1 dentro do escopo local vale {n1}")

    n1 = 2
    print(f"N1 no escopo global vale {n1}")
    funcao()


def exemplo_parametros():
    """
    Demonstra passagem de parâmetro por valor.
    """

    def func(b):
        a = 8
        b += 4
        c = 2
        print(f"A dentro do escopo local vale {a}")
        print(f"B dentro do escopo local vale {b}")
        print(f"C dentro do escopo local vale {c}")

    a = 5
    func(a)
    print(f"A fora do escopo local vale {a}")


def exemplo_global_keyword():
    """
    Demonstra o uso da palavra-chave global.
    """

    def func(b):
        global a
        a = 8
        b += 4
        c = 2
        print(f"A dentro do escopo local vale {a}")
        print(f"B dentro do escopo local vale {b}")
        print(f"C dentro do escopo local vale {c}")

    a = 5
    func(a)
    print(f"A fora do escopo local vale {a}")


def main():
    print("\n=== Escopo simples ===")
    exemplo_escopo_simples()

    print("\n=== Global vs Local ===")
    exemplo_global_vs_local()

    print("\n=== Parâmetros ===")
    exemplo_parametros()

    print("\n=== Palavra-chave global ===")
    exemplo_global_keyword()


if __name__ == "__main__":
    main()
