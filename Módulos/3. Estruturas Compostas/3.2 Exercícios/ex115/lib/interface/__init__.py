def leia_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg))
        except (ValueError, TypeError):
            print("\033[0;31mERRO! Digite um número inteiro válido!\033[m")
        except KeyboardInterrupt:
            print("\033[0;31mO usuário não digitou o número inteiro!\033[m")
            return 0


def linha(tam: int = 40) -> str:
    return "-" * tam


def cabecalho(txt: str) -> None:
    print(linha())
    print(txt.center(40))
    print(linha())


def menu(lista: list[str]) -> int:
    cabecalho("MENU PRINCIPAL")
    for idx, item in enumerate(lista, start=1):
        print(f"\033[33m{idx}\033[m - \033[34m{item}\033[m")
    print(linha())
    return leia_int("\033[32mOpção digitada: \033[m")
