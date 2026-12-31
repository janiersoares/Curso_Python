# Exercicio - Lista de tarefas
'''
Exercício - Lista de tarefas com desfazer e refazer
todo = [] -> lista de tarefas
todo = ['fazer café'] -> Adicionar fazer café
todo = ['fazer café', 'caminhar'] -> Adicionar caminhar
desfazer = ['fazer café',] -> Refazer ['caminhar']
desfazer = [] -> Refazer ['caminhar', 'fazer café']
refazer = todo ['fazer café']
refazer = todo ['fazer café', 'caminhar']
'''
# MINHA SOLUÇÃO
'''
comandos = ['listar', 'desfazer', 'refazer']
tarefas = []
lixeira = []

while True:
    comando = print('Comandos: listar, desfazer, refazer')
    digitar = input('Digite uma tarefa ou comando: ')

    if digitar not in comandos:
        tarefas.append(digitar)
        print('Lista de tarefas')
        for item in tarefas:
            print(f'- {item}')

    elif digitar == comandos[0]:
        print('Lista de tarefas')
        for item in tarefas:
            print(f'- {item}')

    elif digitar == comandos[1]:
        if not tarefas:
            print('Nada para desfazer!')
        else:   
            descartado = tarefas.pop()
            lixeira.append(descartado)
            print('Lista de tarefas')
            for item in tarefas:
                print(f'- {item}')

    elif digitar == comandos[2]:
        if not lixeira:
            print('Nada para Refazer!')
        else:    
            tarefas.append(lixeira[-1])
            lixeira.pop()
            print('Lista de tarefas')
            for item in tarefas:
                print(f'- {item}')
'''
# SOLUÇÃO DO PROFESSOR
import os


def listar(tarefas):
    print()
    if not tarefas:
        print('Nenhuma tarefa para listar')
        return
    print('Tarefas')
    for tarefa in tarefas:
        print(f'- {tarefa}')
    print()

def desfazer(tarefas, tarefas_refazer):
    print()
    if not tarefas:
        print('Nenhuma tarefa para desfazer')
        return
    tarefa = tarefas.pop()
    print(f'{tarefa=} removida da lista.')
    tarefas_refazer.append(tarefa)
    print()
    listar(tarefas)

def refazer(tarefas, tarefas_refazer):
    print()
    if not tarefas_refazer:
        print('Nenhuma tarefa para refazer')
        return
    tarefa = tarefas_refazer.pop()
    print(f'{tarefa=} adicionada na lista.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)
    

def adicionar(tarefa, tarefas):
    print()
    tarefa = tarefa.strip()
    if not tarefa:
        print('você não digitou nada')
        return
    print(f'{tarefa=} adicionada na lista.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)
    


tarefas = []
tarefas_refazer = []

while True:
    print('Comandos: listar, desfazer, refazer')
    tarefa = input('Digit um comando: ')

    # GUARD CLAUSE (EVITANDO O USO DE IF)
    comandos = {
        'listar': lambda: listar(tarefas),
        'desfazer': lambda: desfazer(tarefas, tarefas_refazer),
        'refazer': lambda: refazer(tarefas, tarefas_refazer),
        'clear': lambda: os.system('cls'),
        'adicionar': lambda: adicionar(tarefa, tarefas),  # noqa: B023
    }
    comando = comandos.get(tarefa) if comandos.get(tarefa) is not None else \
        comandos['adicionar']
    comando()


'''
    if tarefa == 'listar':
        listar(tarefas)
        continue

    elif tarefa == 'desfazer':
        desfazer(tarefas, tarefas_refazer)
        listar(tarefas)
        continue

    elif tarefa == 'refazer':
        refazer(tarefas, tarefas_refazer)
        listar(tarefas)
        continue

    elif tarefa == 'clear':
        os.system('cls')
        continue

    else:
        adicionar(tarefa, tarefas)
        listar(tarefas)
        continue
'''