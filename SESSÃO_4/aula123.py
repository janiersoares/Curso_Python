# AULA 123(192 - json)
import json
from pathlib import Path

'''
pessoa = {
    'nome': 'Luiz Otávio',
    'sobrenome': 'Miranda',
    'enderecos': [
        {'rua': 'R1', 'numero': 32},
        {'rua': 'R2', 'numero': 55},
    ],
    'altura': 1.8,
    'numeros_preferidos': (2, 4, 6, 8, 10),
    'dev': True,
    'nada': None,
}

BASE_DIR = Path(__file__).parent
CAMINHO_ARQUIVO = BASE_DIR / 'aula123.json'

with open(CAMINHO_ARQUIVO, 'w', encoding='utf-8') as arquivo:
    json.dump(
        pessoa,
        arquivo,
        ensure_ascii=False,
        indent=2
    )
'''
BASE_DIR = Path(__file__).parent
CAMINHO_ARQUIVO = BASE_DIR / 'aula123.json'

with open(CAMINHO_ARQUIVO, 'r', encoding='utf-8') as arquivo:
    pessoa = json.load(arquivo)    
    print(pessoa['nome'])
    print(type(pessoa))

