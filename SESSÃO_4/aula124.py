# AULA 124(193)
# Problema dos parâmetros mutáveis em funções Python

def adiciona_clientes(nome, lista=None):
    if lista is None:
        lista = []
    lista.append(nome)
    return lista

cliente1 = adiciona_clientes('Janier')
adiciona_clientes('Heros', cliente1)

cliente2 = adiciona_clientes('Marceli')
adiciona_clientes('pandora', cliente2)

cliente3 = adiciona_clientes('Sol')
adiciona_clientes('Edu', cliente3)

print(cliente1)
print(cliente2)
print(cliente3)

