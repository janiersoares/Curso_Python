# AULA 102(158)
'''
Recarregando módulos com importlib e singleton

O módulo python é carregado uma unica vez, sempre que quiser recarregar
deve-se usar importlib.reload(nome_do_modulo)
'''
import importlib

import teste_modulo

print(teste_modulo.nome)

for i in range(10):
    print(i)
    importlib.reload(teste_modulo)

print('fim')