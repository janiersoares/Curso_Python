# Projeto de calculadora de IMC para treino de lógica de programação.
print('### CALCULADORA DE IMC ###')
nome = input('Digite seu nome: ')
peso = float(input('Digite seu peso: '))
altura = float(input('Digite sua altura: '))

imc = peso / (altura ** 2)

print(f'Olá {nome}. Seu IMC é {imc:.2f}.')


######

# Refazendo o projeto de outra forma.

print('### CALCULADORA DE IMC ###')

while True:
    nome = input('Digite seu nome: ').upper()

    nome = nome.strip()

    if not nome:
        print('você precisa digitar seu nome.')
        continue
    try:
        peso = float(input('Digite seu peso: '))

        altura = float(input('Digite sua altura: '))

        if peso <= 0 or altura <= 0:
            print('Peso ou altura devem ser maior que 0.')
            continue

        imc = peso / (altura ** 2)

        print(f'Olá {nome}. Seu IMC é {imc:.2f}')
        
        repetir = input('Deseja fazer novamente? ').lower()

        if repetir.startswith('s'):
            continue
        else:
            break

    except ValueError:
        print('Valor digitado errado.')