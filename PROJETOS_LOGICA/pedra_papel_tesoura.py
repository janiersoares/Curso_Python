# TREINO DE LÓGICA BÁSICA
'''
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


'''


# REFAZENDO SOZINHO SEM OLHAR!!!

import random
import time

print('=' * 30)
print('PEDRA, PAPEL E TESOURA')
print('=' * 30)

opcoes = ['pedra', 'papel', 'tesoura']

jogador_venceu = 0
computador_venceu = 0

while True:
    escolha_jogador = input('Escolha uma opção: ').strip().lower()

    if escolha_jogador not in opcoes:
        print('ESCOLHA INVÁLIDA. ESCOLHA DE NOVO!')
        continue

    escolha_computador = random.choice(opcoes)

    time.sleep(1)
    print(f'Computador escolheu: {escolha_computador}')
    if ((escolha_jogador == 'pedra' and escolha_computador == 'tesoura') or
        (escolha_jogador == 'papel' and escolha_computador == 'pedra') or
        (escolha_jogador == 'tesoura' and escolha_computador == 'papel')):
        print('VOCÊ GANHOU!!!')
        jogador_venceu += 1

    elif escolha_jogador == escolha_computador:
        print('EMPATE. NINGUÉM GANHOU')

    else:
        print('VOCÊ PERDEU!!!')
        computador_venceu += 1

    continuar = input('Deseja continuar jogando? ').strip().lower()
    if not continuar.startswith('s'):
        print('Placar do jogo...')
        time.sleep(1.5)
        print(f'Jogador: {jogador_venceu}')
        print(f'Computador: {computador_venceu}')
        if jogador_venceu > computador_venceu:
            print('VOCÊ VENCEU O JOGO!!!')
        elif jogador_venceu == computador_venceu:
            print('O JOGO TERMINOU EMPATADO!!!')
        else:
            print('VOCÊ PERDEU O JOGO!!!')
        break