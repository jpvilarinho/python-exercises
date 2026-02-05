# Faça um programa que tenha uma função notas() que pode receber várias notas de alunos e vai retornar um dicionário
# com as seguintes informações:
# - Quantidade de notas
# - A maior nota
# - A menor nota
# - A média da turma
# - A situação (opcional)


CHAVE_MEDIA = "média"
CHAVE_SITUACAO = "situação"


def notas(*n, sit=False):
    """
    -> Função para analisar notas e situações de vários alunos
    :param n: uma ou mais notas dos alunos
    :param sit: Opcional e indica se deve ou não adicionar a situação
    :return: dicionário com várias informações sobre a situação do aluno
    """

    r = {}
    r['total'] = len(n)
    r['maior'] = max(n)
    r['menor'] = min(n)
    r[CHAVE_MEDIA] = sum(n) / len(n)

    if sit:
        if r[CHAVE_MEDIA] >= 7:
            r[CHAVE_SITUACAO] = 'BOA'
        elif r[CHAVE_MEDIA] >= 5:
            r[CHAVE_SITUACAO] = 'RAZOÁVEL'
        else:
            r[CHAVE_SITUACAO] = 'RUIM'

    return r


# Programa principal
resp = notas(5.5, 2.5, 1.5, sit=True)
print(resp)
