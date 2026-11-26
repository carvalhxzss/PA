################################################################
# Descrição: Elaborar um programa que leia uma matriz A do     #
# tipo vetor com 20 elementos inteiros. Construir uma matriz B #
# em que cada elemento é o somatório de 1 até o valor do       #
# elemento correspondente da matriz A.                         #
# Parâmetros de entrada: 20 valores inteiros                   #
# Valores de saída: Os elementos da matriz B                   #
# Autor:                 Yago Luan Carvalho                    #
################################################################

A = []
B = []

print("Digite 20 números inteiros:")
for i in range(20):
    valor = int(input(f"Elemento A[{i}]: "))
    A.append(valor)

for valor in A:
    soma = 0
    for n in range(1, valor + 1):
        soma = soma + n
    B.append(soma)

print("\nElementos da matriz B:")
for i in range(20):
    print(f"B[{i}] = {B[i]}")
