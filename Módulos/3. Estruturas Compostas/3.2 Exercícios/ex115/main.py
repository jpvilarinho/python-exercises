from time import sleep

from lib.arquivo import arq_existe, cadastrar, criar_arq, ler_arq
from lib.interface import cabecalho, leia_int, menu


arq = "cursoemvideo.txt"

if not arq_existe(arq):
    criar_arq(arq)

while True:
    resp = menu(["Cadastrar uma pessoa nova", "Ver lista de pessoas cadastradas", "Sair do programa"])

    if resp == 1:
        cabecalho("Novo Cadastro!")
        nome = input("Nome: ").strip()
        idade = leia_int("Idade: ")
        cadastrar(arq, nome, idade)

    elif resp == 2:
        ler_arq(arq)

    elif resp == 3:
        cabecalho("Saindo do sistema, fim do programa!")
        break

    else:
        print("\033[31mERRO! Digite uma opção válida!\033[m")

    sleep(2)
