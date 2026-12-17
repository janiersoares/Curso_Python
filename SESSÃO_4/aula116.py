# AULA 116(179)
'''
filter - é um filtro funcional

filter(funcao, iteravel): mantém apenas os itens em que a função retorna True
(no exemplo, p['preco'] > 100) e descarta o resto.

Retorna um iterador: assim como o map, ele não cria uma lista pronta na memória
e se esgota depois de percorrido com list(), for, etc.

Alternativa pythônica: no dia a dia, quase sempre se substitui por
list comprehension com if ([p for p in produtos if p['preco'] > 100]),
que costuma ser mais legível.
'''

def print_iter(iterator):
    print(*list(iterator), sep='\n')
    print()


produtos = [
    {'nome': 'Produto 5', 'preco': 10.00},
    {'nome': 'Produto 1', 'preco': 22.32},
    {'nome': 'Produto 3', 'preco': 10.11},
    {'nome': 'Produto 2', 'preco': 105.87},
    {'nome': 'Produto 4', 'preco': 69.90},
]

'''
novos_produtos = [
    p for p in produtos
    if p['preco'] > 100
]
'''
novos_produtos = filter(
    lambda p: p['preco'] > 100,
    produtos
)

print_iter(produtos)
print_iter(novos_produtos)