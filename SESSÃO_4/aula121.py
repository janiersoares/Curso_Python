# Criando arquivos com Python
'''
Por que usar with open(...) as arquivo:: é o context manager
— ele abre o arquivo e fecha automaticamente ao sair do bloco,
mesmo se der erro no meio (evita arquivo travado/corrompido).

Os únicos 3 modos que você precisa decorar agora:

'r' → ler (read, dá erro se o arquivo não existir).
Carregar dados salvos quando o programa abre
(ex.: ler o histórico de corridas ou o arquivo de configurações).
Ler um arquivo que outra pessoa te mandou (CSV de extrato bancário,
TXT de lista de clientes, JSON de resposta de API).
___

'w' → escrever (write, cria o arquivo ou apaga tudo e escreve do zero).
Salvar/sobrescrever um arquivo inteiro atualizado (ex.: gravar o dados.json
do Driver Dash com o novo saldo e lista de corridas).
Gerar relatórios novos (ex.: um resumo_mensal.txt ou relatorio.csv pronto
para mandar no WhatsApp).

'a' → adicionar (append, cria se não existir e escreve no final,
sem apagar o que já estava lá).
Logs de sistema: toda vez que acontece um erro ou uma ação importante,
você adiciona uma linha no final de um erros.log sem apagar o histórico anterior.
Anotar uma nova entrada simples em um diário ou histórico linha por linha.

'''
caminho = 'teste.txt'

with open(caminho, 'w', encoding='utf-8') as arquivo:
    arquivo.write('Linha 1\n')
    arquivo.write('Linha 2\n')

with open(caminho, 'r', encoding='utf-8') as arquivo:
    print(arquivo.read())