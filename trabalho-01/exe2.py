#mensagem de boas-vindas e cardápio
print('Bem-vindo à Loja de Gelados da Isadora Almeida')
print('-' * 22, 'Cardápio', '-' * 24)
print('---|   TAMANHO   |   Cupuaçu (CP)   |   Açaí (AC)   |---')
print('---|      P      |     R$ 9.00      |   R$ 11.00    |---')
print('---|      M      |     R$ 14.00     |   R$ 16.00    |---')
print('---|      G      |     R$ 18.00     |   R$ 20.00    |---')
print('-' * 56)

#acumulador
valor_total = 0

while True:
    #solicita sabor e tamanho
    sabor = input('Entre com o sabor desejado (CP/AC):').upper()
    if not (sabor == 'CP' or sabor == 'AC'):
        print('Sabor inválido. Tente novamente.\n')
        continue

    tamanho = input('Entre com o tamanho desejado (P/M/G):').upper()
    if not (tamanho == 'P' or tamanho == 'M' or tamanho == 'G'):
        print('Tamanho inválido. Tente novamente.\n')
        continue

    if (sabor == 'CP'):
        nome_sabor = 'Cupuaçu' #nome1 para sabor
        if (tamanho == 'P'):
            valor = 9
        elif (tamanho == 'M'):
            valor = 14
        elif (tamanho == 'G'):
            valor = 18
    elif (sabor == 'AC'):
        nome_sabor = 'Açaí' #nome2 para sabor
        if (tamanho == 'P'):
            valor = 11
        elif (tamanho == 'M'):
            valor = 16
        elif(tamanho == 'G'):
            valor = 20

    #soma do valor de todos os pedidos
    valor_total += valor

    #resumo até então do pedido
    print(f'Você pediu um {nome_sabor} no tamanho {tamanho}: R$ {valor}\n')

    pedido = (input('Deseja pedir mais alguma coisa (S/N)?')).upper()
    if (pedido == 'S'):
        continue #se sim, repete processo
    else:
        break #se não, finaliza processo

#valor total do pedido no final
print(f'O valor total a ser pago: R$ {valor_total:.2f}')



