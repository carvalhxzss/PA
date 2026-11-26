################################################################
# Descrição: Elaborar um programa que leia 15 elementos reais  #
# para uma matriz A. Construir uma matriz B observando a lei:  #
# todo elemento da matriz A que possuir índice par deve ser    #
# dividido por 2; caso contrário, multiplicado por 1.5.        #
# Parâmetros de entrada: 15 valores reais                      #
# Valores de saída: Os elementos da matriz B                   #
# Autor:                 Yago Luan Carvalho                    #
################################################################

A = []
B = []

print("Digite 15 números reais:")
for i in range(15):
    valor = float(input(f"Elemento A[{i}]: "))
    A.append(valor)

for i in range(15):
    if i % 2 == 0:  # índice par
        B.append(A[i] / 2)
    else:           # índice ímpar
        B.append(A[i] * 1.5)

print("\nElementos da matriz B:")
for i in range(15):
    print(f"B[{i}] = {B[i]}")
