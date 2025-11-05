#boas-vindas e informações iniciais
print('Bem-vindo à Loja da Isadora Almeida')
valor = float(input('Entre com o valor do produto:'))
qnt = float(input('Entre com a quantidade do produto:'))

if (valor < 2500): #valor menor que 2500 não há desconto
    total = valor * qnt
    print(f'Valor total: R${total:.2f}')
    print('Sem desconto.')
elif (valor >= 2500 and valor < 6000):
    total = valor * qnt
    desconto = total * 0.04 #desconto de 4%
    res = total - desconto
    print(f'Valor total SEM desconto: R${total:.2f}')
    print(f'Valor total COM desconto: R${res:.2f}')
elif (valor >= 6000 and valor < 10000):
    total = valor * qnt
    desconto = total * 0.07 #desconto de 7%
    res = total - desconto
    print(f'Valor total SEM desconto: R${total:.2f}')
    print(f'Valor total COM desconto: R${res:.2f}')
else: #se valor for 10000 ou mais
    total = valor * qnt
    desconto = total * 0.11 #desconto de 11%
    res = total - desconto
    print(f'Valor total SEM desconto: R${total:.2f}')
    print(f'Valor total COM desconto: R${res:.2f}')





