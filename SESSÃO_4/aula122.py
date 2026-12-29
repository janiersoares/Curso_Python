# AULA 122(JSON pt1)
import json
import os

'''
Em JSON existem 6 tipos de dados:
bolean - (true e false)
number - (12345, 1.1)
null - (none)
"string" - (texto)
array - (parecido com lista[])
object - (parecido com dicionario{})
'''
# Exemplo de dados JSON
'''
pessoas = [
    { "name": "Janier", "lastname": "Soares" },
    { "name": "Marceli", "lastname": "Souza" },
]
pessoa = {
    "name": "Janier",
    "age": 28
    "addresses": [{ "line1": "av. brasil" }, {"line2": "av. dario" }]
}
'''
'''
pessoas = [
    {
        "nome": 'maria',
        "sobrenome": 'vieira',
        "idade": 25,
        "ativo": False,
        "notas": ['A', 'A+'],
        "telefones": {
            "residencial": "00 0000-0000",
            "celular": "00 0000-0000",
        }
    },
    {
        "nome": 'Joana',
        "sobrenome": 'Moreira',
        "idade": 32,
        "ativo": True,
        "notas": ['B', 'A'],
        "telefones": {
            "residencial": "00 0000-0000",
            "celular": "00 0000-0000",
        }
    },
]

BASE_DIR = os.path.dirname(__file__)
SAVE_TO = os.path.join(BASE_DIR, 'aula122-python.json')

with open(SAVE_TO, 'w') as file:
    json.dump(pessoas, file, indent=2)

print(json.dumps(pessoas, indent=2))
'''

BASE_DIR = os.path.dirname(__file__)
JSON_FILE = os.path.join(BASE_DIR, 'aula122-python.json')

with open(JSON_FILE, 'r') as file:
    pessoas = json.load(file)

    for pessoa in pessoas:
        print(pessoa['nome'])