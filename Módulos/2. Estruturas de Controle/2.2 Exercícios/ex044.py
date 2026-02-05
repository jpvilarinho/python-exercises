# Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:
# - à vista dinheiro/cheque: 10% de desconto
# - à vista no cartão: 5% de desconto
# - em até 2x no cartão: preço normal
# - 3x ou mais no cartão: 20% de juros

MENSAGEM_RESULTADO = "O valor final do produto é igual a R${:.2f}"

val = float(input("Digite o valor do produto: R$"))
print(
    """Escolha uma das formas de pagamento:
[ 1 ] Pagamento à vista no dinheiro/cheque
[ 2 ] Pagamento à vista no cartão
[ 3 ] Pagamento em até 2x no cartão
[ 4 ] Pagamento em 3x ou mais no cartão"""
)

opcao = int(input("Digite sua opção: "))

if opcao == 1:
    total = val - val * 0.10
    print(MENSAGEM_RESULTADO.format(total))
elif opcao == 2:
    total = val - val * 0.05
    print(MENSAGEM_RESULTADO.format(total))
elif opcao == 3:
    total = val
    print(MENSAGEM_RESULTADO.format(total))
elif opcao == 4:
    total = val + val * 0.20
    print(MENSAGEM_RESULTADO.format(total))
else:
    print("Opção inválida, tente novamente!")
