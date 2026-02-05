# Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário.
# No final, mostre o conteúdo da estrutura na tela.

CHAVE_NOME = "Nome"
CHAVE_MEDIA = "Média"
CHAVE_SITUACAO = "Situação"

aluno = {}

aluno[CHAVE_NOME] = input("Digite o nome do aluno: ")
aluno[CHAVE_MEDIA] = float(input(f'Digite a média de {aluno[CHAVE_NOME]}: '))

if aluno[CHAVE_MEDIA] >= 7:
    aluno[CHAVE_SITUACAO] = "Aprovado!"
elif 5 <= aluno[CHAVE_MEDIA] <= 6.9:
    aluno[CHAVE_SITUACAO] = "Recuperação!"
else:
    aluno[CHAVE_SITUACAO] = "Reprovado!"

for k, v in aluno.items():
    print(f"{k} é igual a {v}")
