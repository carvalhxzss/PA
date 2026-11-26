################################################################
# Descrição: Elaborar um programa que leia sucessivamente      #
# valores numéricos e apresente no final o somatório, a média  #
# e o total de valores lidos. O programa deve parar quando o   #
# usuário fornecer um valor negativo (menor que zero).         #
# Parâmetros de entrada: Valores numéricos positivos (até      #
# digitar um negativo)                                         #
# Valores de saída: Somatório, média e quantidade de valores   #
# Autor:                 Yago Luan Carvalho                    #
################################################################

soma = 0
quantidade = 0

while True:
    valor = float(input("Digite um valor (negativo para encerrar): "))
    if valor < 0:
        break
    soma = soma + valor
    quantidade = quantidade + 1

if quantidade > 0:
    media = soma / quantidade
    print(f"Somatório: {soma}")
    print(f"Média: {media}")
    print(f"Total de valores lidos: {quantidade}")
else:
    print("Nenhum valor positivo foi informado.")
