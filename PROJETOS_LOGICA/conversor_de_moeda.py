# CONVERSOR DE MOEDAS

'''
print('#' * 40)
dolar = 5.50

valor_em_reais = float(input('Quanto em reais? (R$) '))

conversao = dolar * valor_em_reais

print(f'{valor_em_reais:.2f} reais são {conversao:.2f} dolares.')
print('#' * 40)
'''

#############
# ALGORITMO REFEITO POR MIM 


import time

dolar = 5.30
euro = 6.50
libra = 7.41
moedas_lista = ['dolar', 'euro', 'libra']

moedas = ['Dolar $', 'Euro €', 'Libra £']
print('$' * 40)
print('Qual conversão voce quer fazer? ')
for moeda in moedas:
    print(moeda)

while True:
    moeda_conversao = input('Escolha uma moeda: ').strip().lower()

    if not moeda_conversao:
        print('Você precisa escolher uma moeda.')
        continue

    elif moeda_conversao not in moedas_lista:
        print('Você precisa escolher uma moeda válida.')
        continue
        

    try:    
        valor_reais = float(input('Quanto em reais? ($) '))

        time.sleep(1)

        if not valor_reais:
            print('Você precisa digitar o valor em reais.')
            continue

    except ValueError:
        print('Válido apenas números.')
        continue

    if moeda_conversao == 'dolar':
        print(f'{valor_reais} reais são {valor_reais / dolar:.2f} dolares.')


    elif moeda_conversao == 'euro':
        print(f'{valor_reais} reais são {valor_reais / euro:.2f} euros.')


    elif moeda_conversao == 'libra':
        print(f'{valor_reais} reais são {valor_reais / libra:.2f} libras.')    


    repetir = input('Deseja fazer outra consulta? ').strip().lower()

    if repetir.startswith('s'):
        continue

    else:
        print('Até a próxima!')
        break