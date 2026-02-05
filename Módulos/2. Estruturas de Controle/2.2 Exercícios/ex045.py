# Crie um programa que faça o computador jogar Jokenpô com você.

from random import randint

EMPATE = "Empate, jogue de novo!"
JOGADOR_VENCEU = "Jogador venceu!"
PC_VENCEU = "Computador venceu!"
JOGADA_INVALIDA = "Jogada inválida!"

ITEMS = ["Pedra", "Papel", "Tesoura"]

print(
    """Opções:
[ 0 ] Pedra
[ 1 ] Papel
[ 2 ] Tesoura"""
)

esc_j = int(input("Qual a sua jogada? "))
esc_pc = randint(0, 2)

if esc_j not in (0, 1, 2):
    print(JOGADA_INVALIDA)
    exit()

print(f"O computador escolheu {ITEMS[esc_pc]}")
print(f"O jogador escolheu {ITEMS[esc_j]}")

if esc_pc == esc_j:
    print(EMPATE)
elif (esc_j - esc_pc) % 3 == 1:
    print(JOGADOR_VENCEU)
else:
    print(PC_VENCEU)
