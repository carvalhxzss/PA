################################################################
# Descrição: Escrever um programa que calcule e apresente o    #
# somatório do número de grãos de trigo que se pode obter num  #
# tabuleiro de xadrez, colocando 1 grão no primeiro quadro e   #
# dobrando a quantidade em cada quadro seguinte até o 64º.     #
# Parâmetros de entrada: Nenhum                                #
# Valores de saída: O total de grãos no tabuleiro (64 casas)   #
# Autor:                 Yago Luan Carvalho                    #
################################################################

graos = 1
total = 0

for casa in range(1, 65):
    total = total + graos
    graos = graos * 2

print(f"Total de grãos no tabuleiro: {total}")
