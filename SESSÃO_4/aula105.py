# AULA 105(166)
'''
Variaveis livres + nonlocal (locals, globals)
'''

def fora(x):
    a = x   # variavel livre para quem esta dentro

    def dentro():
        #print(locals())
        #print(dentro.__code__.co_freevars)
        return a
    return dentro

dentro1 = fora(10)
dentro2 = fora(20)

print(dentro1())
print(dentro2())
print()

#######################

def concatenar(string_inicial):
    valor_final = string_inicial

    def interna(valor_a_concatenar=''):
        nonlocal valor_final    # informa o python que essa variavel vem de u escopo acima
        valor_final += valor_a_concatenar
        return valor_final
    return interna

c = concatenar('a')
print(c('b'))
print(c('c'))
print(c('d'))

final = c()
print(final)