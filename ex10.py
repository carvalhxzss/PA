################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma #
# dimensão com dez elementos numéricos inteiros. Apresentar o  #
# total de elementos ímpares existentes na matriz e o          #
# percentual desses ímpares em relação à quantidade total de   #
# elementos armazenados.                                       #
# Parâmetros de entrada: 10 valores inteiros                   #
# Valores de saída: Quantidade de ímpares e percentual         #
# Autor:                 Yago Luan Carvalho                    #
################################################################

A = []

print("Digite 10 números inteiros:")
for i in range(10):
    valor = int(input(f"Elemento A[{i}]: "))
    A.append(valor)

impares = 0
for valor in A:
    if valor % 2 != 0:
        impares = impares + 1

percentual = (impares / 10) * 100

print(f"\nTotal de elementos ímpares: {impares}")
print(f"Percentual de ímpares: {percentual:.1f}%")
