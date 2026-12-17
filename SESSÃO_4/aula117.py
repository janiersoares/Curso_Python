# AULA 117(180)
'''
reduce - faz a redução de um iterável em um valor
'''
from functools import reduce

produtos = [
    {'nome': 'Produto 5', 'preco': 10.0},
    {'nome': 'Produto 1', 'preco': 22.3},
    {'nome': 'Produto 3', 'preco': 10.1},
    {'nome': 'Produto 2', 'preco': 105.8},
    {'nome': 'Produto 4', 'preco': 69.9},
]

def funcao_do_reduce(acumulador, produto):
    print('acumulador', acumulador)
    print('produto', produto)
    print()
    return acumulador + produto['preco']


total = reduce(
    funcao_do_reduce,
    produtos,
    0
)

print('Total é', total)