# AULA 98 (153)

# try, except, else e finally
'''
try - tenta executar alguma função

except - filtra algum erro e pode executar uma mensagem de informação.

else(pouco usado) - executado caso o codigo ocorra sem erros.

finally - sempre será executado mesmo que ocorra um erro, independente
de qualquer situação que ocorra antes dele.


***POSSIVEIS COMBINAÇÕES***
try + except
try + except + esle + finally
try + finally

# DOCUMENTAÇÃO 
https://docs.python.org/3/builtins/exceptions.html
'''

try:
    print('ABRIR ARQUIVO')
    a = 8
    b = 0
    c = a / b

except ZeroDivisionError as e:
    print(e.__class__.__name__)
    print(e)
    print('DIVIDIU POR ZERO')

else:
    print('NÃO DEU ERRO')

finally:
    print('FINALLY EXECUTADO')