################################################################
# Descrição: Elaborar um programa que apresente os resultados  #
# das potências do valor de base 3, elevado a um expoente que  #
# varie do valor 0 até o valor 15. O programa deve apresentar  #
# os valores 1, 3, 9, 27, ... 14348907. Não use o operador de   #
# exponenciação. Resolva com laço.                             #
# Parâmetros de entrada: Nenhum                                #
# Valores de saída: As potências de 3 de 0 até 15              #
# Autor:                 Yago Luan Carvalho                    #
################################################################

resultado = 1
print(resultado)  # 3^0 = 1

for expoente in range(1, 16):
    resultado = resultado * 3
    print(resultado)
