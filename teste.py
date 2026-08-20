# 1. Entrada de dados
nome = input('Digite o seu nome: ')
idade = int(input('Digite a sua idade: '))

# 2. Variável de condição
maior_de_idade = idade >= 18

# 3. Estrutura condicional
if maior_de_idade:
    print(f'Seu nome é {nome}, você tem {idade} anos e é maior de idade.')
else:
    print(f'Seu nome é {nome}, você tem {idade} anos e é menor de idade.')