################################################################
# Descrição: Escrever um programa que calcule a área total em  #
# metros de uma residência. O programa solicita nome, largura  #
# e comprimento de cada cômodo, mostra a área do cômodo e      #
# pergunta se deseja continuar. Se o usuário responder "NÃO",  #
# apresenta o valor total acumulado da área residencial.       #
# Parâmetros de entrada: Nome, largura e comprimento dos       #
# cômodos + resposta S/N                                       #
# Valores de saída: Área de cada cômodo e área total final     #
# Autor:                 Yago Luan Carvalho                    #
################################################################

area_total = 0.0

while True:
    nome = input("Digite o nome do cômodo: ")
    largura = float(input("Digite a largura (metros): "))
    comprimento = float(input("Digite o comprimento (metros): "))

    area = largura * comprimento
    area_total = area_total + area

    print(f"Área do cômodo '{nome}': {area:.2f} m²")

    continua = input("Deseja continuar calculando novos cômodos? (SIM/NÃO): ").strip().upper()
    if continua == "NÃO" or continua == "NAO":
        break

print(f"\nÁrea total da residência: {area_total:.2f} m²")
