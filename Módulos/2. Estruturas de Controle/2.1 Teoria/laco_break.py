"""
laco_break.py

Exemplos de while, break e sentinela (valores que encerram o loop).
"""

MSG_999 = "Digite um número (999 para parar): "
MSG_0 = "Digite um número (0 para parar): "
MSG_NUM = "Digite um número: "


def exemplo_contador_ate_10() -> None:
    cont = 1
    while cont <= 10:
        print(cont, " -> ", end="")
        cont += 1
    print("Acabou!")


def exemplo_while_true_com_break() -> None:
    """
    Demonstra while True com break de um jeito que realmente itera:
    conta de 1 a 10 e interrompe ao chegar no 10.
    """
    cont = 1
    while True:
        print(cont, " -> ", end="")
        if cont == 10:
            break
        cont += 1
    print("Acabou!")


def exemplo_sentinela_999_sem_break() -> None:
    """Lê números até digitar 999 (sem usar break)."""
    n = int(input(MSG_999))
    while n != 999:
        n = int(input(MSG_999))


def exemplo_tres_leituras() -> None:
    """Lê exatamente 3 números."""
    cont = 0
    while cont < 3:
        _ = int(input(MSG_NUM))
        cont += 1


def exemplo_sentinela_0() -> None:
    """Lê números até digitar 0."""
    n = int(input(MSG_0))
    while n != 0:
        n = int(input(MSG_0))


def exemplo_soma_com_999_errado() -> None:
    """
    Exemplo didático: forma ruim de somar com 999,
    subtraindo 999 no final.
    """
    n = s = 0
    while n != 999:
        n = int(input(MSG_999))
        s += n
    s -= 999
    print("A soma vale {}".format(s))


def exemplo_soma_com_break() -> None:
    """Forma correta: usa break para não somar o 999."""
    s = 0
    while True:
        n = int(input(MSG_999))
        if n == 999:
            break
        s += n
    print("A soma vale {}".format(s))


def main() -> None:
    print("\n=== contador até 10 ===")
    exemplo_contador_ate_10()

    print("\n=== while True com break ===")
    exemplo_while_true_com_break()

    # Exemplos interativos (com input):
    # exemplo_sentinela_999_sem_break()
    # exemplo_tres_leituras()
    # exemplo_sentinela_0()
    # exemplo_soma_com_999_errado()
    # exemplo_soma_com_break()


if __name__ == "__main__":
    main()
