# Usuário insere nome e quantidade de produtos

print('Olá, seja bem-vindo ao caixa.')
nome = input('Qual o seu nome? ')
n = int(input('Quantos produtos você deseja passar? '))


# Para cada produto, usuário insere preço e quantidade

preco_total = 0

for i in range(n):
    preco = float(input(f'\nQual o preço do produto {i+1}? '))
    qtd = int(input(f'Qual a quantidade do produto {i+1}? '))

    preco_total += preco * qtd


# Aplicar desconto caso válido:
#   - Total da compra acima de 200, desconto de 10%

desc = 0

if preco_total >= 200:
    desc = 0.1


#   - Total da compra acima de 100, desconto de 5%

elif preco_total >= 100:
    desc = 0.05


#   - Total da compra abaixo de 100, desconto de 0%

valor_final = preco_total - (preco_total * desc)


# Imprimir a nota fiscal, contendo o nome do cliente, 
# o preço total, valor do desconto aplicado e o valor final a pagar

print('\n'*3)
print('---------------------------------------')
print(f'Cliente: {nome}')
print(f'Preço total: R${preco_total}')
print(f'Valor do desconto: R${desc * preco_total}')
print(f'Valor final: R${valor_final}')
print('---------------------------------------')