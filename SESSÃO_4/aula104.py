# AULA 104(164/165)
'''
Exercicio - Adiando execução de funções

Exercicio para aprender a adiar a execução de uma função,
nele é preciso "guardar" um valor fixo para soma e 
outro para multiplicação.
'''

def soma(x, y):
    return x + y


def multiplica(x, y):
    return x * y


def criar_funcao(funcao, x):
    def interna(y):
        return funcao(x, y)
    return interna


soma_com_cinco = criar_funcao(soma, 5)
multiplica_por_dez = criar_funcao(multiplica, 10)

print(soma_com_cinco(10))
print(multiplica_por_dez(10))