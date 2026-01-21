
def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2

def divisao(n1, n2):
    try:
        return n1 / n2
    except ZeroDivisionError:
        return 'Não é possivel dividir por zero'

def divisao_inteira(n1, n2):
    return n1 // n2

def resto_divisao(n1, n2):
    return n1 % n2
