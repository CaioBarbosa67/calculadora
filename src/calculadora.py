def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b


def potencia(a, b):
    return a ** b


def raiz(a):
    if a < 0:
        raise ValueError("Não existe raiz quadrada real de número negativo")
    return a ** 0.5


def porcentagem(valor, percentual):
    return valor * percentual / 100
