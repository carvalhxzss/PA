################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B #
# de uma dimensão com 12 elementos cada. A matriz A só aceita  #
# valores divisíveis por 2 ou 3. A matriz B só aceita valores  #
# que não sejam múltiplos de 5. A validação deve ser feita     #
# pelo programa. Construir a matriz C com a junção de A e B    #
# (24 elementos) e apresentá-la.                               #
# Parâmetros de entrada: 12 valores válidos para A e 12 para B #
# Valores de saída: Os 24 elementos da matriz C                #
# Autor:                 Yago Luan Carvalho                    #
################################################################

A = []
B = []
C = []

print("=== Matriz A (valores divisíveis por 2 ou 3) ===")
while len(A) < 12:
    valor = int(input(f"Digite o elemento A[{len(A)}]: "))
    if valor % 2 == 0 or valor % 3 == 0:
        A.append(valor)
    else:
        print("Valor inválido! Deve ser divisível por 2 ou 3. Tente novamente.")

print("\n=== Matriz B (valores que NÃO são múltiplos de 5) ===")
while len(B) < 12:
    valor = int(input(f"Digite o elemento B[{len(B)}]: "))
    if valor % 5 != 0:
        B.append(valor)
    else:
        print("Valor inválido! Não pode ser múltiplo de 5. Tente novamente.")

# Junção das matrizes
C = A + B

print("\nElementos da matriz C (junção de A e B):")
for i in range(24):
    print(f"C[{i}] = {C[i]}")
