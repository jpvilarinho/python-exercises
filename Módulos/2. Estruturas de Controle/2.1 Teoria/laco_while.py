"""
laco_while.py

Exemplos com while e cenários clássicos (sentinela, continuar, par/ímpar).
"""

def exemplo_for_x_while() -> None:
    for c in range(1, 10):
        print(c)
    print("Fim!")

    c = 1
    while c < 10:
        print(c)
        c += 1
    print("Fim!")


def exemplo_le_4_valores_for() -> None:
    for _ in range(1, 5):
        _ = int(input("Digite um valor: "))
    print("Fim!")


def exemplo_sentinela_0() -> None:
    n = 1
    while n != 0:
        n = int(input("Digite um valor (0 para parar): "))
    print("Fim!")


def exemplo_continuar_s_n() -> None:
    r = "S"
    while r == "S":
        _ = int(input("Digite um valor: "))
        r = input("Quer continuar? [S/N] ").strip().upper()
    print("Fim!")


def exemplo_conta_pares_impares() -> None:
    n = 1
    par = impar = 0

    while n != 0:
        n = int(input("Digite um valor (0 para parar): "))
        if n == 0:
            break
        if n % 2 == 0:
            par += 1
        else:
            impar += 1

    print("Você digitou {} pares e {} ímpares!".format(par, impar))


def main() -> None:
    exemplo_for_x_while()

    # Interativos:
    # exemplo_le_4_valores_for()
    # exemplo_sentinela_0()
    # exemplo_continuar_s_n()
    # exemplo_conta_pares_impares()


if __name__ == "__main__":
    main()
