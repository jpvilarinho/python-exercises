"""
variaveis_opcionais.py

Demonstra o uso de parâmetros opcionais (valores padrão) em funções Python.

Conteúdo abordado:

- Como definir valores padrão em parâmetros
- Como chamar funções passando:
  - todos os parâmetros
  - apenas alguns
  - nenhum
- Como usar parâmetros nomeados (keyword arguments)

Objetivo didático:
Mostrar como funções ficam mais flexíveis quando usamos valores padrão.
"""


def somar(a: int = 0, b: int = 0, c: int = 0) -> None:
    """
    Faz a soma de até três valores e mostra o resultado na tela.

    :param a: Primeiro valor (opcional)
    :param b: Segundo valor (opcional)
    :param c: Terceiro valor (opcional)
    :return: None
    """
    s = a + b + c
    print(f"A soma vale {s}")


def main() -> None:
    print("\n=== chamadas normais ===")
    somar(1, 2, 3)
    somar(3, 4)
    somar()

    print("\n=== chamadas com todos os parâmetros ===")
    somar(3, 3, 5)

    print("\n=== parâmetros nomeados (keyword arguments) ===")
    somar(b=4, c=2)
    somar(c=3, b=2)


if __name__ == "__main__":
    main()
