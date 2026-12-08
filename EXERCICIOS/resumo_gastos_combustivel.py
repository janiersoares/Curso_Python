# EXERCICIO RESUMO DE GASTOS COMBUSTIVEL

def resumo_gastos_combustivel(litros_lista, preco_litro_lista):
    intervalo = min(len(litros_lista), len(preco_litro_lista))
    custo = [round(litros_lista[i] * preco_litro_lista[i], 2) for i in range(intervalo)]
    total = round(sum(custo), 2)
    return f'Cada abastecimento: {custo} \nTotal: {total}'

litros_lista = [25.0, 30.0, 20.5]
preco_litro_lista = [5.80, 5.95, 6.10, 5.75]

print(resumo_gastos_combustivel(litros_lista, preco_litro_lista))