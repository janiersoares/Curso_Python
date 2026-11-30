# AULA 97 (151 e 152)

# Try, except, else e finally
'''
Em Python erros são clases.

De acordo com o "Zen of Python"(python -c 'import this'), não é uma boa pratica silenciar um erro,
portanto, devemos sempre tratar os erros, filtrar eles de forma clara e
nunca silenciar o erro.
'''

try:
    a = 18
    b = 0
    print('linha 1'[12])
    c = a / b
    print('linha 2')
    
except ZeroDivisionError:           # Erro quando divide por zero
    print('Dividiu por zero.')

except NameError:                   # Erro quando uma variavel não esta definida
    print('Nome b não está definido.')

except (TypeError, IndexError) as erro: # Possivel filtrar mais de um erro por bloco com ()
    print('Type error + IndexError', erro) # "as" cria uma variavel
    print('MSG: ', erro)    # Exibe a mensagem do erro
    print('Nome: ', erro.__class__.__name__)    # Exibe o nome da classe.    

except Exception:       # Abrange quase todo ou todo tipo de erro.                                  # noqa: BLE001
    print('Erro desconhecido')