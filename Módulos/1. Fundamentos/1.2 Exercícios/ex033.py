# Faça um programa que leia três números e mostre qual é o maior e qual é o menor.

MENSAGEM = "Digite um valor: "

def main() -> None:
    n1 = int(input(MENSAGEM))
    n2 = int(input(MENSAGEM))
    n3 = int(input(MENSAGEM))

    numeros = [n1, n2, n3]

    menor = min(numeros)
    maior = max(numeros)

    if menor == maior:
        print("Os 3 valores são iguais.")
    else:
        print(f"O menor valor digitado é {menor}")
        print(f"O maior valor digitado é {maior}")


if __name__ == "__main__":
    main()
