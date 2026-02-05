"""
laco_for.py

Exemplos de laço for com range e leituras com input.
"""

def exemplo_oi_6_vezes() -> None:
    for _ in range(1, 7):
        print("Oi")
    print("Fim")

def exemplo_oi_e_fim_dentro() -> None:
    for _ in range(1, 7):
        print("Oi")
        print("Fim")

def exemplo_imprime_contador() -> None:
    for c in range(1, 7):
        print(c)
    print("Fim")

def exemplo_contagem_regressiva() -> None:
    for c in range(6, 0, -1):
        print(c)
    print("Fim")

def exemplo_pares_ate_6() -> None:
    for c in range(0, 7, 2):
        print(c)
    print("Fim")

def exemplo_ate_n() -> None:
    n = int(input("Digite um número: "))
    for c in range(0, n + 1):
        print(c)
    print("Fim")

def exemplo_range_parametrizado() -> None:
    i = int(input("Início: "))
    f = int(input("Fim: "))
    p = int(input("Passo: "))
    for c in range(i, f + 1, p):
        print(c)
    print("Fim")

def exemplo_le_3_valores() -> None:
    for _ in range(0, 3):
        _ = int(input("Digite um valor: "))
    print("Fim")

def exemplo_somatorio_4_valores() -> None:
    s = 0
    for _ in range(0, 4):
        n = int(input("Digite um valor: "))
        s += n
    print("O somatório de todos os valores foi {}".format(s))
    print("Fim")

def main() -> None:
    exemplo_oi_6_vezes()
    exemplo_imprime_contador()
    exemplo_contagem_regressiva()
    exemplo_pares_ate_6()

    # Interativos:
    # exemplo_ate_n()
    # exemplo_range_parametrizado()
    # exemplo_le_3_valores()
    # exemplo_somatorio_4_valores()

if __name__ == "__main__":
    main()
