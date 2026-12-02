# AULA 100 (155)
'''
Módulos padrão do Python (import, from, as e *)

inteiro - import nome_modulo
vantagens: você tem o namespace do módulo
desvantagens: nomes grandes
'''
import sys

print(sys.platform)

'''
partes - from nome_modulo import objeto1, objeto2
vantagens: nomes pequenos 
desvantagens: sem o namespace do modulo
'''
from sys import exit, platform

print('janier')
print(platform)
exit() # Encerra a execução do programa

'''
alias 1 - import nome_modulo as apelido
alias 2 - import objeto as apelido
vantagens: voce pode reservar nomes para o seu codigo
desvantagens: pode ficar fora do padrão da linguagem
'''
import sys as s                                                             # noqa: I001
from sys import exit as ex                                                  # noqa: F401
from sys import platform as pf                                              # noqa: F401

sys = 'janier'
print(s.platform)
print(sys)

'''
má pratica - from nome_modulo import *
vantagens: importa tudo do módulo
desvantagens: importa tudo do módulo
'''
from sys import *                                                         # noqa: I001
print(platform)
exit()