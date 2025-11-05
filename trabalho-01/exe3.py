#mensagem de boas vindas
print('Bem-vindo à Copiadora da Isadora Almeida')

#serviço inicial
def escolha_servico():
    while True:
        print('Escolha o serviço desejado:')
        print("DIG - Digitalização")
        print("ICO - Impressão Colorida")
        print("IPB - Impressão Preto e Branco")
        print("FOT - Fotocópia")

        servico = input('>>>').upper()

        if (servico == 'DIG'):
            return 1.10 #valor por página
        elif (servico == 'ICO'):
            return 1.00
        elif (servico == 'IPB'):
            return 0.40
        elif (servico == 'FOT'):
            return 0.20
        else:
            print('Escolha inválida. Entre com o tipo do serviço novamente.\n')

# definição de número de páginas
def num_pagina():
    while True:
        try:
            paginas = int(input('Entre com o número de páginas:'))

            if (paginas < 20):
                return paginas
            elif (paginas < 200):
                return paginas
            elif (paginas < 2000):
                return paginas
            elif (paginas < 20000):
                return paginas
            else:
                print('Não aceitamos tantas páginas de uma vez.\n')
        except ValueError: #se digitar número errado
            print('Por favor, entre com o número de páginas novamente.\n')

#serviços extras
def servico_extra():
    while True:
        print("Deseja adicionar algum serviço extra?")
        print("1 - Encadernação Simples (R$ 15)")
        print("2 - Encadernação de Capa Dura (R$ 40)")
        print("0 - Não desejo mais nada")

        try:
            extra = int(input('>>>'))
            if (extra == 1):
                return 15
            elif (extra == 2):
                return 40
            elif (extra == 0):
                return 0
            else:
                print('Opção inválida! Tente novamente.\n')
                continue
        except ValueError:
            print('Por favor, digite um número válido.\n')


#programa principal
servico_principal = escolha_servico()
numero_paginas = num_pagina()
servico_adicional = servico_extra()

#aplicando desconto para cada quantidade de páginas
if numero_paginas < 20:
    preco_por_pagina = servico_principal
    desconto_aplicado = False  #sem desconto se menos de 20 páginas
elif numero_paginas < 200:
    preco_por_pagina = servico_principal * 0.85  # 15% de desconto
    desconto_aplicado = True
elif numero_paginas < 2000:
    preco_por_pagina = servico_principal * 0.80  # 20% de desconto
    desconto_aplicado = True
elif numero_paginas < 20000:
    preco_por_pagina = servico_principal * 0.75  # 25% de desconto
    desconto_aplicado = True
else:
    preco_por_pagina = servico_principal
    desconto_aplicado = False  #páginas além do limite

#calculando total (considerando desconto)
total = (preco_por_pagina * numero_paginas) + servico_adicional

#resultado dos pedidos
print(f'Número de páginas: {numero_paginas}')
print(f'Serviço escolhido: R$ {preco_por_pagina:.2f} por página.')
if (desconto_aplicado):
    print('Com desconto aplicado.')
else:
    print('Nenhum desconto aplicado. Menos de 20 páginas.')
print(f'Serviço extra: R$ {servico_adicional:.2f}')
print(f'Total a pagar: R$ {total:.2f}')

