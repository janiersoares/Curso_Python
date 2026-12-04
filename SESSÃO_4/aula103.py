# AULA 103(162)
# EXERCICIO
'''
Aumente os preços dos produtos a seguir em 10%
Gere novos_produtos por deep copy(cópia profunda)

Ordene os produtos por nome decrescente (do maior para o menor)
Gere produtos_ordenados_por_nome por deep copy

Ordene os produtos por preco crescente (do menor para o maior)
Gere produtos_ordenados_por_preco por deep copy.
'''
import copy

from dados import produtos

novos_produtos = [
    {**item, 'preco': round(item['preco'] * 1.1, 2)}
    for item in copy.deepcopy(produtos)
]

print(*produtos, sep='\n')
print()
print(*novos_produtos, sep='\n')
print()

produtos_ordenados_por_nome = sorted(
    copy.deepcopy(produtos),
    key=lambda p: p['nome'],
    reverse=True
)
print(*produtos_ordenados_por_nome, sep='\n')
print()

produtos_ordenados_por_preco = sorted(
    copy.deepcopy(novos_produtos),
    key=lambda p: p['preco']
)
print(*produtos_ordenados_por_preco, sep='\n')
print()