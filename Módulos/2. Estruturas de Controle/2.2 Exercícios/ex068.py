# Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador perder,
# mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint

vitorias = 0

while True:
    jogador = int(input("Diga um valor: "))
    pc = randint(0, 10)
    total = jogador + pc

    tipo = " "
    while tipo not in ("P", "I"):
        tipo = input("Par ou Ímpar [P/I]: ").strip().upper()

    print(f"Você jogou {jogador} e o computador {pc}. Total de {total} ", end="")
    print("= PAR" if total % 2 == 0 else "= ÍMPAR")

    deu_par = (total % 2 == 0)
    jogador_escolheu_par = (tipo == "P")

    if deu_par == jogador_escolheu_par:
        print("Você venceu!")
        vitorias += 1
        print("Vamos jogar novamente!")
    else:
        print("Você perdeu!")
        break

print(f"Fim de jogo! Você venceu {vitorias} vez(es) consecutiva(s).")
