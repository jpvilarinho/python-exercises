def arq_existe(nome: str) -> bool:
    try:
        with open(nome, "rt", encoding="utf-8"):
            return True
    except FileNotFoundError:
        return False
    except OSError:
        return False


def criar_arq(nome: str) -> None:
    try:
        with open(nome, "wt", encoding="utf-8") as arquivo:
            arquivo.write("")   # cria/trunca o arquivo
    except OSError as erro:
        print(f"Ocorreu o seguinte erro: {erro}")
    else:
        print(f"Arquivo {nome} criado com sucesso!")



def ler_arq(nome: str) -> None:
    try:
        with open(nome, "rt", encoding="utf-8") as arquivo:
            print("-" * 40)
            print("Pessoas Cadastradas".center(40))
            print("-" * 40)

            for linha in arquivo:
                dado = linha.strip().split(";")
                if len(dado) != 2:
                    continue

                nome_pessoa, idade = dado[0], dado[1]
                print(f"{nome_pessoa:<30}{idade:>3} anos")

    except FileNotFoundError:
        print("Arquivo não encontrado!")
    except OSError as erro:
        print(f"Erro ao ler o arquivo: {erro}")


def cadastrar(arq: str, nome: str = "desconhecido", idade: int = 0) -> None:
    try:
        with open(arq, "at", encoding="utf-8") as arquivo:
            arquivo.write(f"{nome};{idade}\n")
    except OSError as erro:
        print(f"Houve um erro ao escrever no arquivo: {erro}")
    else:
        print(f"Novo registro de {nome} adicionado com sucesso!")
