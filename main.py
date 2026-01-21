import calculadora

def operador(operacao, n1, n2):
    match operacao:
        case '+':
            return calculadora.somar(n1, n2)
        case '-':
            return calculadora.subtrair(n1, n2)
        case '*':
            return calculadora.multiplicar(n1, n2)
        case '/':
            return calculadora.divisao(n1, n2)
        case '//':
            return calculadora.divisao_inteira(n1, n2)
        case '%':
            return calculadora.resto_divisao(n1 ,n2)
        case _:
            return 'Operação inválida'
            
    
print('Calculadora(Duvidosa)')
try:
    n1 = int(input('Digite um numero: '))
    n2 = int(input('Digite um numero: '))
except ValueError:
    print('Digite apenas números')
    exit()

operacao = input('Digite o operador: ')
print(operador(operacao, n1, n2))

