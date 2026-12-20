# AULA 118(181, 182)
'''
Funções recursivas e recursividade
- funções que podem se chamar de volta
- úteis p/ dividir problemas grandes em partes menores
Toda função recursiva deve ter?
- um problema que possa ser dividido em partes menores
- um caso recursivo que resolve o pequeno problema
- um caso base que para a recursão
- fatorial - n! = 5! = 5 * 4 * 3 * 2 * 1 = 120
* um valor x vezes todos os anteriores a ele, maiores que 1
'''

def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
print(factorial(150))
# print(factorial(1000))
print()


import sys

sys.setrecursionlimit(1004)
'''
O Python tem um limite de recursão, como proteção
para não sobrecarregar o computador.
'''

def recursiva(inicio=0, fim=4):
    print(inicio, fim)

    # caso base
    if inicio >= fim:
        return fim

    # caso recursivo
    # contar até chegar ao final
    inicio += 1
    return recursiva(inicio, fim)

print(recursiva(0, 4))