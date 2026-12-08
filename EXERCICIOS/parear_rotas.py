# EXERCICIO PAREAR ROTAS 
from itertools import zip_longest


def parear_rotas(horarios, valores):
    intervalos = min(len(horarios), len(valores))

    return [
        (horarios[i], valores[i]) for i in range(intervalos)
    ]

horarios = ['07:00', '08:30', '10:00']
valores = [18.50, 24.00, 15.00, 32.00]

print(parear_rotas(horarios, valores))
print()

# COM FUNCÇÃO ZIP

print(list(zip(horarios, valores)))
print()

# COM FUNÇÃO ZIP_LONGEST(MAIOR LISTA)

print(list(zip_longest(horarios, valores, fillvalue='HORARIO INDEFINIDO')))