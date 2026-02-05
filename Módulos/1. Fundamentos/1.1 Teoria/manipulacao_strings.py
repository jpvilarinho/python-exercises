"""
manipulacao_strings.py

Exemplos de manipulação de strings em Python.
"""

FRASE_INICIAL = "   Curso em Vídeo Python   "

def exemplo_prints_basicos(frase: str) -> None:
    """Demonstra strip, rstrip e lstrip."""
    print(frase)
    print(frase.strip())   # remove espaços à esquerda e à direita
    print(frase.rstrip())  # remove espaços à direita
    print(frase.lstrip())  # remove espaços à esquerda


def exemplo_contagem_e_fatiamento(frase: str) -> None:
    """Demonstra contagem e fatiamento de strings."""
    print(frase.upper().count("O"))  # conta 'O' após upper

    # Fatiamentos
    print(frase[3:13])    # da 4ª até a 12ª posição
    print(frase[:13])     # do início até a 12ª posição
    print(frase[13:])     # da 12ª posição até o final
    print(frase[1:15:2])  # até a 14ª, pulando de 2 em 2
    print(frase[1::2])    # da 1ª até o final, pulando de 2 em 2
    print(frase[::2])     # do início ao fim, pulando de 2 em 2

    print(len(frase))  # tamanho da frase (inclui espaços)


def exemplo_transformacoes(frase: str) -> None:
    """Demonstra replace e variações de caixa (upper/lower/title)."""
    print(frase.replace("Python", "Android"))  # substitui "Python" por "Android"
    print(frase.upper())
    print(frase.lower())
    print(frase.capitalize())
    print(frase.title())


def exemplo_split_join_e_busca(frase: str) -> None:
    """Demonstra split, join, operador 'in' e find."""
    print(frase.split())      # lista de palavras
    print("-".join(frase))    # separa letras com '-'
    print(len(frase.strip())) # tamanho sem espaços nas pontas

    frase_trocada = frase.replace("Python", "Android")
    print(frase_trocada)

    print("Curso" in frase_trocada)              # verifica se contém
    print(frase_trocada.lower().find("vídeo"))   # posição de início

    dividido = frase_trocada.split()
    print(dividido[2][3])  # 3º item, 4º caractere


def main() -> None:
    """Executa todos os exemplos."""
    frase = FRASE_INICIAL

    print("\n=== básicos (strip/lstrip/rstrip) ===")
    exemplo_prints_basicos(frase)

    print("\n=== contagem e fatiamento ===")
    exemplo_contagem_e_fatiamento(frase)

    print("\n=== transformações ===")
    exemplo_transformacoes(frase)

    print("\n=== split/join/busca ===")
    exemplo_split_join_e_busca(frase)


if __name__ == "__main__":
    main()
