"""
Arquivo de exemplos didáticos sobre DICIONÁRIOS em Python.

Aqui você aprende:
- como acessar valores
- como usar f-strings com dicionários
- keys(), values() e items()
- percorrer dicionários com for
- deletar, atualizar e adicionar campos
- lista de dicionários
- uso correto do .copy()
"""


def exemplo_basico_acesso():
    # Dicionário com informações de uma pessoa
    pessoas = {"nome": "João", "sexo": "M", "idade": 18}

    # Acesso direto aos valores pelas chaves
    print(pessoas["nome"])
    print(pessoas["idade"])


def exemplo_fstrings():
    pessoas = {"nome": "João", "sexo": "M", "idade": 18}

    # Usando f-string para mostrar valores do dicionário
    print(f"O {pessoas['nome']}.")
    print(f"O {pessoas['nome']} tem {pessoas['idade']} anos.")


def exemplo_keys_values_items():
    pessoas = {"nome": "João", "sexo": "M", "idade": 18}

    # Retorna todas as chaves
    print(pessoas.keys())

    # Retorna todos os valores
    print(pessoas.values())

    # Retorna pares chave/valor
    print(pessoas.items())


def exemplo_loops():
    pessoas = {"nome": "João", "sexo": "M", "idade": 18}

    # Percorrendo apenas as chaves
    for k in pessoas.keys():
        print(k)

    # Percorrendo apenas os valores
    for v in pessoas.values():
        print(v)

    # Percorrendo chave e valor ao mesmo tempo
    for k, v in pessoas.items():
        print(f"{k} = {v}")


def exemplo_delete_update_add():
    pessoas = {"nome": "João", "sexo": "M", "idade": 28}

    # Remove um campo do dicionário
    del pessoas["sexo"]

    # Atualiza um valor existente
    pessoas["nome"] = "Pedro"

    # Adiciona um novo campo
    pessoas["peso"] = 82.2

    # Mostra o dicionário final
    for k, v in pessoas.items():
        print(f"{k} = {v}")


def exemplo_lista_de_dicionarios():
    # Lista que vai guardar vários dicionários
    brasil = []

    # Cada estado é um dicionário
    estado1 = {"UF": "Rio de Janeiro", "Sigla": "RJ"}
    estado2 = {"UF": "São Paulo", "Sigla": "SP"}

    # Adicionando os dicionários à lista
    brasil.append(estado1)
    brasil.append(estado2)

    # Exibindo os dados
    print(estado1)
    print(estado2)
    print(brasil)

    # Acessando posições da lista
    print(brasil[0])
    print(brasil[1])

    # Acessando campos internos
    print(brasil[0]["UF"])
    print(brasil[1]["Sigla"])


def exemplo_input_com_copy():
    """
    Demonstra por que usar .copy() ao adicionar dict em uma lista.

    Sem o .copy():
    - todos os elementos da lista apontariam para o MESMO dicionário
    - no final ficariam todos iguais

    Com .copy():
    - cada estado vira um dicionário independente
    """

    estado = {}
    brasil = []

    # Lendo 3 estados
    for _ in range(3):
        estado["UF"] = input("Unidade Federativa: ").strip()
        estado["Sigla"] = input("Sigla do estado: ").strip()

        # Copia o dicionário antes de adicionar
        brasil.append(estado.copy())

    print(brasil)

    # Mostra cada estado
    for e in brasil:
        print(e)

    # Mostra campos e valores
    for e in brasil:
        for k, v in e.items():
            print(f"O campo {k} tem valor {v}")

    # Mostra apenas os valores
    for e in brasil:
        for v in e.values():
            print(v, end=" ")
        print()


def main():
    print("\n=== exemplo_basico_acesso ===")
    exemplo_basico_acesso()

    print("\n=== exemplo_fstrings ===")
    exemplo_fstrings()

    print("\n=== exemplo_keys_values_items ===")
    exemplo_keys_values_items()

    print("\n=== exemplo_loops ===")
    exemplo_loops()

    print("\n=== exemplo_delete_update_add ===")
    exemplo_delete_update_add()

    print("\n=== exemplo_lista_de_dicionarios ===")
    exemplo_lista_de_dicionarios()

    # Exemplo com input (ative quando quiser testar):
    # print("\n=== exemplo_input_com_copy ===")
    # exemplo_input_com_copy()


if __name__ == "__main__":
    main()
