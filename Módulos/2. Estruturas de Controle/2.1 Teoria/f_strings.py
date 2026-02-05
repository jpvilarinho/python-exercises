"""
f_strings.py

Demonstra diferentes formas de formatação de strings:
- f-strings (Python 3.6+)
- str.format
- formatação antiga com %
- alinhamento e formatação numérica
"""


def exemplo_soma_com_break() -> None:
    """Lê números até digitar 999 e soma os valores."""
    n = s = 0
    while True:
        n = int(input("Digite um número: "))
        if n == 999:
            break
        s += n

    print(f"A soma vale {s}")


def exemplo_formatacao_basica() -> None:
    """Compara f-string, .format e %."""
    nome = "José"
    idade = 33

    print(f"O {nome} tem {idade} anos")              # Python 3.6+
    print("O {} tem {} anos".format(nome, idade))    # Python até 3.5
    print("O %s tem %d anos" % (nome, idade))        # Python 2 (legado)


def exemplo_salario_formatado() -> None:
    """Mostra formatação de float com 2 casas decimais e alinhamento."""
    nome = "José"
    idade = 33
    salario = 987.35

    print(f"O {nome} tem {idade} anos e ganha R${salario:.2f}")
    print(f"O {nome:20} tem {idade} anos e ganha R${salario:.2f}")   # alinhado à esquerda
    print(f"O {nome:^20} tem {idade} anos e ganha R${salario:.2f}")  # centralizado
    print(f"O {nome:-^20} tem {idade} anos e ganha R${salario:.2f}") # centralizado com preenchimento


def main() -> None:
    print("\n=== Exemplo: soma com break (digite 999 para parar) ===")
    # Descomente para testar com input:
    # exemplo_soma_com_break()

    print("\n=== Exemplo: formatação básica ===")
    exemplo_formatacao_basica()

    print("\n=== Exemplo: salário formatado ===")
    exemplo_salario_formatado()

if __name__ == "__main__":
    main()
