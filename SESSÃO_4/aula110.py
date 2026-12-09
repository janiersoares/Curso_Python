# AULA 110(173)
''''
Considerando duas listas de inteiros ou floats (lista A e lista B)
Some os valores nas listas retornando uma nova lista com os valores somados:
Se uma lista for maior que a outra, a soma só vai considerar o tamanho da
menor.

Exemplo:
lista_a = [1, 2, 3, 4, 5, 6, 7]
lista_b = [1, 2, 3, 4]
=================== resultado
lista_soma = [2, 4, 6, 8]
'''
lista_a = [1, 2, 3, 4, 5, 6, 7]
lista_b = [1, 2, 3, 4]

def somar_listas(lista_1, lista_2):
    limite = min(len(lista_1), len(lista_2))
    return [lista_1[i] + lista_2[i] for i in range(limite)]

print(somar_listas(lista_a, lista_b))
print()
##########################################################

# FORMAS QUE O PROFESSOR FEZ PRA RESOLVER O MESMO PROBLEMA

lista_soma = [x + y for x, y in zip(lista_a, lista_b)]
print(lista_soma)
print()

## 

lista_soma2 = []
for i, _ in enumerate(lista_b):
    lista_soma2.append(lista_a[i] + lista_b[i])
print(lista_soma2)