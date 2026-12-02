# TREINO DE LÓGICA BÁSICA

import random
import time

print('=' * 30)
print('PEDRA, PAPEL E TESOURA')
print('=' * 30)

opcoes = ['pedra', 'papel', 'tesoura']

vitorias_computador = 0
vitorias_jogador = 0


while True:
    escolha_jogador = input('Escolha uma opção: ').strip().lower()

    if escolha_jogador not in opcoes:
        print('Escolha inválida. Tente novamente.')
        continue

    
    print('O computador está pensando...')
    time.sleep(1.5)

    escolha_computador = random.choice(opcoes)
    print(f'O computador escolheu {escolha_computador}.')
    print(f'Você escolheu {escolha_jogador}.')

    if escolha_jogador == escolha_computador:
        print('EMPATE. NINGUÉM GANHOU.')

    elif ((escolha_jogador == 'pedra' and escolha_computador == 'tesoura') 
        or (escolha_jogador == 'tesoura' and escolha_computador == 'papel') 
        or (escolha_jogador == 'papel' and escolha_computador == 'pedra')):
        print('VOCÊ GANHOU!!!')
        vitorias_jogador += 1

    else:
        print('VOCÊ PERDEU!!!')
        vitorias_computador += 1

    repetir = input('Deseja jogar de novo? ').strip().lower()

    if repetir.startswith('s'):
        continue

    else:
        print('Placar do jogo...')
        time.sleep(1.5)
        print(f'Jogador: {vitorias_jogador}')
        print(f'Computador: {vitorias_computador}')
        print('Até a próxima.')
        break