# AULA 106(167 e 168)
'''
Funções decoradoras e decoradores
Decorar = Adicionar / Remover / Restringir / Alterar
Funcções decoradoras são funcções que decoram outras funções 
Decoradores são usados para fazer o Python usar as funções 
decoradoras em outras funções

Decoradores no Python são "Syntax shugar"(Açucar sintático)
'''
def criar_funcao(func):
    def interna(*args, **kwargs):
        print('Vou te decorar')
        for arg in args:
            e_string(arg)
        resultado = func(*args, **kwargs)
        resultado += ' Heros'
        print(f'O seu resultado foi {resultado}.')
        print('Ok, agora você foi decorada')
        return resultado
    return interna


@criar_funcao
def inverte_string(string):
    print(f'{inverte_string.__name__}')
    return string[::-1]


def e_string(param):
    if not isinstance(param, str):
        raise TypeError('parametro deve ser uma string')


invertida = inverte_string('123')
print(invertida)