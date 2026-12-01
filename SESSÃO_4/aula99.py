# AULA 99(154)
'''
raise - lançando exceções (erros)

RAISE - 
    existe pra informar pra nós mesmos e pros outros programadores
    o que esta ocorrendo no erro e retornar uma mensagem clara.

Programadores gostam de erros!

ERROS SÃO LEGAIS!

'''
def nao_aceito_zero(d):
    if d == 0:
        raise ZeroDivisionError('Você dividiu por zero')
    return True

def deve_ser_int_ou_float(n):
    tipo_n = type(n)
    if not isinstance(n, (float, int)):
        raise TypeError(    
            f'"{n}" deve ser int ou float. '
            f'"{tipo_n.__name__}" enviado.'
        )
    return True   

def divide(n, d):
    deve_ser_int_ou_float(n)
    deve_ser_int_ou_float(d)
    nao_aceito_zero(d)
    return n / d


print(divide(8, 2))