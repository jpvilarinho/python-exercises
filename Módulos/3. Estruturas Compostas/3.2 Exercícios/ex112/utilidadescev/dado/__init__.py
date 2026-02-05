def leia_dinheiro(msg: str) -> float:
    while True:
        entrada = input(msg).replace(",", ".").strip()

        # Aceita coisas tipo "123", "123.45"
        try:
            valor = float(entrada)
        except ValueError:
            print(f"\033[0;31mERRO: {entrada} é um preço inválido!\033[m")
            continue

        # Para bloquear negativo, descomenta:
        # if valor < 0:
        #     print(f"\033[0;31mERRO: {entrada} é um preço inválido!\033[m")
        #     continue

        return valor


def leia_int(msg: str) -> int:
    while True:
        entrada = input(msg).strip()
        try:
            return int(entrada)
        except ValueError:
            print("ERRO! Digite um número inteiro!")
