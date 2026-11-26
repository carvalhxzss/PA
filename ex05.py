################################################################
# Descrição: Elaborar um programa que apresente o resultado    #
# inteiro da divisão de dois números (dividendo e divisor).    #
# Não utilize o operador de divisão inteira. Use laço. O       #
# resultado (quociente) é quantas vezes o divisor cabe no      #
# dividendo.                                                   #
# Parâmetros de entrada: Dividendo e divisor (números)         #
# Valores de saída: O quociente inteiro da divisão             #
# Autor:                 Yago Luan Carvalho                    #
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Erro: divisão por zero não é permitida.")
else:
    quociente = 0
    restante = abs(dividendo)

    while restante >= abs(divisor):
        restante = restante - abs(divisor)
        quociente = quociente + 1

    # Ajusta o sinal do quociente se necessário
    if (dividendo < 0 and divisor > 0) or (dividendo > 0 and divisor < 0):
        quociente = -quociente

    print(f"Quociente inteiro: {quociente}")
