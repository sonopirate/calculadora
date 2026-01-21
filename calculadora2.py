#!/diegosono/bin/env python3
# Loop da Calculadora

def calculadora_loop():
    while True:

        # Valores a serem calculados

        print('**Calculadora**')

        num1 = float(input('Digite um numero: '))
        num2 = float(input('Digite outro numero:'))

        # Selecao de operacao

        print('Qual operacao deseja realizar?')
        print('1 - Soma')
        print('2 - Subtracao')
        print('3 - Divisao')
        print('4 - Multiplicacao')
        print('5 - Potencia')
        print('6 - Divisao Inteira')
        print('9 - Sair')

        oper = input('Digite o numero da operacao desejada: ')

        # Calculo

        if (oper == '1'):
            print(' O resultado e: ', num1 + num2)
        elif (oper == '2'):
            print(' O resultado e: ', num1 - num2)
        elif (oper == '3'):
            print(' O resultado e: ', num1 / num2)
        elif (oper == '4'):
            print(' O resultado e: ', num1 * num2)
        elif (oper == '5'):
            print(' O resultado e: ', num1 ** num2)
        elif (oper == '6'):
            print(' O resultado e: ', num1 // num2)
        elif (oper == '9'):
            print('Saindo...')
            break
        else:
            print('Opcao Invalida')

        # Pergunta ao usuario se quer continuar

        print('Obrigado por usar a calculadora\nGostaria de realizar mais operacoes?')
        continuar = input('Digite sim para sim e nao para nao: ')
        if (continuar.lower() == 'sim'):
            pass
        elif (continuar.lower() == 'nao'):
            print('Saindo...')
            break

calculadora_loop()
