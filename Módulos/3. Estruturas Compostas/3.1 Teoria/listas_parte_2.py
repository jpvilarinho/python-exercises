"""
listas_parte_2.py

Listas (parte 2): listas dentro de listas (estrutura tipo "matriz").

Você aprende:
- Lista dentro de lista (sublistas)
- Diferença entre adicionar por referência e por cópia ([:])
- Acesso por índices: galera[i][j]
- Percorrer sublistas com for
- Montar uma lista de pessoas via input usando .clear()
- Contar maiores e menores de idade
"""

ROTULO_GALERA = "galera:"


def exemplo_referencia_mesmo_objeto() -> None:
    """
    Quando você faz galera.append(teste),
    você adiciona a MESMA lista (referência).

    Se depois mudar 'teste', as entradas antigas em 'galera'
    podem acabar "mudando junto", porque apontam para o mesmo objeto.
    """
    teste: list[object] = []
    teste.append("Gustavo")
    teste.append(40)

    galera: list[list[object]] = []
    galera.append(teste)

    print("teste:", teste)
    print(ROTULO_GALERA, galera)

    # Alterando a lista original
    teste[0] = "Maria"
    teste[1] = 22

    # Adiciona de novo a MESMA referência
    galera.append(teste)

    print("Após alterar 'teste' e adicionar novamente:")
    print(ROTULO_GALERA, galera)


def exemplo_copia_com_fatiamento() -> None:
    """
    Usando teste[:] (ou teste.copy()) você adiciona uma CÓPIA,
    ou seja, cada item da galera fica independente.
    """
    teste: list[object] = ["Gustavo", 40]
    galera: list[list[object]] = []

    galera.append(teste[:])  # cópia
    teste[0] = "Maria"
    teste[1] = 22
    galera.append(teste[:])  # outra cópia

    print("galera (com cópia):", galera)


def exemplo_acesso_por_indices() -> None:
    """Demonstra acessos do tipo galera[i][j]."""
    galera: list[tuple[str, int]] = [("João", 19), ("Ana", 33), ("Joaquim", 13), ("Maria", 45)]

    print(ROTULO_GALERA, galera)
    print("galera[0]:", galera[0])
    print("galera[0][0]:", galera[0][0])
    print("galera[2][1]:", galera[2][1])
    print("galera[3][0]:", galera[3][0])


def exemplo_loops_basicos() -> None:
    """Percorre a lista de pessoas e imprime de diferentes formas."""
    galera: list[tuple[str, int]] = [("João", 19), ("Ana", 33), ("Joaquim", 13), ("Maria", 45)]

    print("\nImprimindo a tupla inteira:")
    for pessoa in galera:
        print(pessoa)

    print("\nImprimindo só os nomes:")
    for nome, _idade in galera:
        print(nome)

    print("\nImprimindo nome e idade formatado:")
    for nome, idade in galera:
        print(f"{nome} tem {idade} anos de idade.")


def montar_galera_por_input(qtd: int = 3) -> list[tuple[str, int]]:
    """
    Lê 'qtd' pessoas do usuário e retorna uma lista de tuplas (nome, idade).

    Por que tupla?
    - é uma estrutura fixa de 2 posições (nome e idade)
    - evita ficar misturando tipos com object
    - o Pylance consegue entender certinho (str, int)
    """
    galera: list[tuple[str, int]] = []

    for _ in range(qtd):
        nome = input("Nome: ").strip()
        idade = int(input("Idade: "))
        galera.append((nome, idade))

    return galera


def exemplo_montagem_com_input() -> None:
    """Demonstra montar a lista com input."""
    galera = montar_galera_por_input(3)
    print(ROTULO_GALERA, galera)


def exemplo_maiores_menores() -> None:
    """
    Monta uma lista com input e conta:
    - maiores de idade (>= 21)
    - menores de idade (< 21)
    """
    galera = montar_galera_por_input(3)

    totmai = 0
    totmen = 0

    for nome, idade in galera:
        if idade >= 21:
            print(f"{nome} é maior de idade!")
            totmai += 1
        else:
            print(f"{nome} é menor de idade!")
            totmen += 1

    print(f"Temos {totmai} maior(es) de idade e {totmen} menor(es) de idade.")


def menu() -> str:
    """Menu simples para escolher o que executar (sem comentários, sem S125)."""
    print(
        """
=== LISTAS PARTE 2 ===
[ 1 ] Referência (mesmo objeto)
[ 2 ] Cópia com fatiamento ([:])
[ 3 ] Acesso por índices
[ 4 ] Loops básicos
[ 5 ] Montagem com input
[ 6 ] Maiores e menores
[ 0 ] Sair
"""
    )
    return input("Escolha uma opção: ").strip()


def main() -> None:
    while True:
        opcao = menu()

        if opcao == "1":
            exemplo_referencia_mesmo_objeto()
        elif opcao == "2":
            exemplo_copia_com_fatiamento()
        elif opcao == "3":
            exemplo_acesso_por_indices()
        elif opcao == "4":
            exemplo_loops_basicos()
        elif opcao == "5":
            exemplo_montagem_com_input()
        elif opcao == "6":
            exemplo_maiores_menores()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
