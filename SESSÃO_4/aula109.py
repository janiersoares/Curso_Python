# Exercicio - Unir listas
'''
Crie uma função zipper (como o zipper de roupas)
O trabalho dessa função será unir duas listas na ordem
Use todos os valores da menor lista
Ex.:
['Salvador', 'Ubatuba', 'Belo Horizonte']
['BA', 'SP', 'MG', 'RJ']
RESULTADO:
[('Salvador', 'BA'), ('Ubatuba', 'SP'), ('Belo Horizonte', 'MG')]
'''
from itertools import zip_longest


def zipper(lista1, lista2):
    intervalo = min(len(lista1), len(lista2))
    return [
        (lista1[i], lista2[i]) for i in range(intervalo)
    ]

l1 = ['Salvador', 'Ubatuba', 'Belo Horizonte']
l2 = ['BA', 'SP', 'MG', 'RJ']
print(zipper(l1, l2))
print()

# FUNÇÃO PRONTA DO PYTHON (ZIP / ZIPLONGEST)

l1 = ['Salvador', 'Ubatuba', 'Belo Horizonte']
l2 = ['BA', 'SP', 'MG', 'RJ', 'SC']
print(list(zip(l1, l2))) # usa a lista menor como base
print()

print(list(zip_longest(l1, l2, fillvalue='SEM CIDADE'))) # usa a lista maior como base