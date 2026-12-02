# AULA 101(156)

# MODULARIZAÇÃO DO CÓDIGO

'''
Entendendo os seus próprios modulos em Python
O primeiro módulo executado chama-se __main__
Você pode importar outro módulo inteiro ou parte do módulo
O Python conhece a pasta onde o __main__ está e as pastas abaico dele
Ele não reconhece as pastas e módulos acima do __main__ por padrão
O Python conhece todos os módulos e pacotes presentes nos caminhos
de sys.path
'''
import sys

sys.path.append('/home')
import teste_modulo
from teste_modulo import soma

print('Este modulo se chama:', __name__)
print(*sys.path, sep='\n')

print(teste_modulo.nome)

print(soma(2, 3))