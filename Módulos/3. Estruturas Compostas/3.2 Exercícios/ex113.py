# Reescreva a função leiaInt() que fizemos no desafio 104, incluindo agora a possibilidade da digitação de um número de
# tipo inválido. Aproveite e crie também uma função leiaFloat() com a mesma funcionalidade.


def leia_int(msg: str) -> int:
    while True:
        try:
            num = int(input(msg))
        except (ValueError, TypeError):
            print('\033[0;31mERRO! Digite um número inteiro válido!\033[m')
            continue
        except KeyboardInterrupt:
            print('\033[0;31mO usuário não digitou o número inteiro!\033[m')
            return 0
        else:
            return num


def leia_float(msg: str) -> float:
    while True:
        try:
            num = float(input(msg))
        except (ValueError, TypeError):
            print('\033[0;31mERRO! Digite um número real válido!\033[m')
            continue
        except KeyboardInterrupt:
            print('\033[0;31mO usuário não digitou o número real!\033[m')
            return 0.0
        else:
            return num


num_1 = leia_int('Digite um número inteiro: ')
num_2 = leia_float('Digite um número real: ')
print(f'O número inteiro digitado foi {num_1} e o número real foi {num_2}')
