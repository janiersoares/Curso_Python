# Criando e usando um requirements.txt
'''
Depois de voce criar o ambiente virtual, o mais correto é criar
o requirements.txt.

Comando: pip freeze > requirements.txt
Esse comando gera um arquivo menor que o ambiente virtual,
o requirents carrega todas as bibliotecas que o projeto possui.
Assim o arquivo "venv" não vai pro github, ja que é muito grande.

Em uma maquina diferente, quando voce for clonar o repositorio,
o venv nao vai junto, mas vai o requirements. Sendo assim, só precida do
comando: python -m venv venv

Depois disso, para instalar todas as bibliotecas que existem
no arquivo requirements.txt é só usar o
comando: pip install -r .\requirements.txt

Para desinstalar algo é só usar o
comando: pip uninstall "nome_da_biblioteca"

Toda vez que voce instalar uma biblioteca nova,
voce precisa atualizar o requirements.txt
com o comando: pip freeze > requirements.txt

Para atualizar o pip é só usar o 
comando: python -m pip install pip --upgrade
'''