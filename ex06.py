################################################################
# Descrição: Elaborar um programa que leia 20 elementos        #
# (valores reais) para temperaturas em graus Celsius e         #
# armazene em uma matriz A de uma dimensão. Ao final           #
# apresentar a menor, a maior e a média das temperaturas.      #
# Parâmetros de entrada: 20 valores reais (temperaturas)       #
# Valores de saída: Menor temperatura, maior temperatura e     #
# média                                                        #
# Autor:                 Yago Luan Carvalho                    #
################################################################

A = []

print("Digite 20 temperaturas em graus Celsius:")
for i in range(20):
    temp = float(input(f"Temperatura {i+1}: "))
    A.append(temp)

menor = A[0]
maior = A[0]
soma = 0.0

for temp in A:
    if temp < menor:
        menor = temp
    if temp > maior:
        maior = temp
    soma = soma + temp

media = soma / 20

print(f"\nMenor temperatura: {menor:.2f} °C")
print(f"Maior temperatura: {maior:.2f} °C")
print(f"Média das temperaturas: {media:.2f} °C")
