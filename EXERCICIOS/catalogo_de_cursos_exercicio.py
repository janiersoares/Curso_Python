import copy

from dados_separados import cursos

print('ORIGINAL')
print(*cursos, sep='\n')
print()
'''
Desconto promocional: aplique 15% de desconto no 'preco' de cada curso,
arredondando para 2 casas decimais, e gere uma nova lista chamada cursos_com_desconto
usando deepcopy (preservando cursos intacta).

Ordenação por título (Z -> A): ordene os cursos em ordem decrescente pelo 'titulo'
e gere cursos_ordenados_por_titulo por deepcopy.

Ordenação por carga horária (menor -> maior): a partir de cursos_com_desconto, ordene
em ordem crescente pela 'carga_horaria' e gere cursos_ordenados_por_carga por deepcopy.

Saída limpa: imprima cada lista uma linha por item no terminal, separando visualmente as
etapas para conferir o resultado.
'''
cursos_com_desconto = [
    
    {**item, 'preco': round(item['preco'] * 0.85, 2)}
    for item in copy.deepcopy(cursos)
]
print('POR DESCONTO')
print(*cursos_com_desconto, sep='\n')
print()

cursos_ordenados_por_titulos = sorted(
    copy.deepcopy(cursos_com_desconto),
    key=lambda item: item['titulo'],
    reverse=True
)
print('POR TITULO Z -> A')
print(*cursos_ordenados_por_titulos, sep='\n')
print()

cursos_ordenados_por_carga = sorted(
    copy.deepcopy(cursos_com_desconto),
    key=lambda item: item['carga_horaria']
)
print('POR CARGA HORARIA')
print(*cursos_ordenados_por_carga, sep='\n')