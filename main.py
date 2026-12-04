# AULAS 159 e 160: Packages e Ponto de Vista do __main__


import package_00
import package_00.aula

print('arquivo: main.py')

print(package_00.vezes_2(5))

print(__name__)

print(package_00.variavell)

print(package_00.variavel)


'''
* **Packages (159):** Pastas que agrupam módulos em um projeto — permitem
organizar arquivos em subpastas e importar usando pontos a partir da raiz do 
rojeto.

  * Sintaxe: `"from package_00.aula import soma"` ou
`"import package_00.aula"` (aí usa `"package_00.aula.soma"`).
* **Ponto de vista do __main__ (160):** O arquivo executado diretamente
vira o `__main__` daquela execução e define a referência de onde o Python
procura os módulos (`sys.path`), independentemente de qual arquivo está
aberto ou de qual arquivo se chama `main.py`.

  * Sintaxe para checar quem é o
`__main__`: `"if __name__ == '__main__':"` (só roda o bloco quando o
arquivo é executado diretamente, não quando é importado).
* **Na prática:** Quando `main.py` é rodado na raiz (`Curso_Python_Luiz`),
um módulo dentro de `package_00` que precisa importar outro arquivo do pacote
funciona com mais segurança usando o caminho a partir da raiz
(`"from package_00.oi import variavell"`), em vez de depender apenas da pasta
interna (`"from oi import variavell"`).

  * Sintaxe quando o módulo importado tem um nome
longo: `"from package_00.aula import soma as somar"`.
'''