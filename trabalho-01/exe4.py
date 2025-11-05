lista_livro = []
id_global = 0

#menu de cadastros
def cadastrar_livro(id):
    print('-' * 54)
    print('-' * 16, 'MENU CADASTRAR LIVRO', '-' * 16)
    nome = input('Qual o nome do livro?')
    autor = input('Qual o nome do autor?')
    editora = input('Qual a editora?')

    #dicionário com dados do livro
    livro = {'id': id, 'nome': nome, 'autor': autor, 'editora': editora}

    # Adicionando livro na lista
    lista_livro.append(livro)
    print('Livro cadastrado com sucesso!')

#menu de consultas
def consultar_livro():
    while True:
        print('-' * 54)
        print('-' * 16, 'MENU CONSULTAR LIVRO', '-' * 16)
        print('Escolha uma opção:')
        print('1 - Consultar Todos')
        print('2 - Consultar por ID')
        print('3 - Consultar por Autor')
        print('4 - Retornar ao Menu')

        opcao = input('>>>')

        if opcao == '1':
            if lista_livro:
                for livro in lista_livro:
                    print(f'ID: {livro["id"]}')
                    print(f'Nome: {livro["nome"]}')
                    print(f'Autor: {livro["autor"]}')
                    print(f'Editora: {livro["editora"]}')
            else:
                print('Não há livros cadastrados.')

        elif opcao == '2':
            id_pesquisa = int(input('Digite o ID do livro:'))
            encontrado = False #para verificar se livro foi encontrado
            for livro in lista_livro:
                if livro['id'] == id_pesquisa:
                    print(f'ID: {livro["id"]}')
                    print(f'Nome: {livro["nome"]}')
                    print(f'Autor: {livro["autor"]}')
                    print(f'Editora: {livro["editora"]}')
                    encontrado = True #confirma que foi encontrado
            if not encontrado:
                print('ID inválido.')

        elif opcao == '3':
            autor_pesquisa = input('Digite o nome do autor:')
            encontrado = False
            for livro in lista_livro:
                if livro['autor'].lower() == autor_pesquisa.lower():
                    print(f'ID: {livro["id"]}')
                    print(f'Nome: {livro["nome"]}')
                    print(f'Autor: {livro["autor"]}')
                    print(f'Editora: {livro["editora"]}')
                    encontrado = True
            if not encontrado:
                print('Autor não encontrado.')

        #retorna ao menu
        elif opcao == '4':
            print('Voltando ao menu...')
            break
        else:
            print('Opção inválida. Tente novamente.')

#opção de remoção de livro
def remover_livro():
    id_remover = int(input('Digite o ID do livro que deseja remover:'))
    encontrado = False
    for livro in lista_livro:
        if livro['id'] == id_remover:
            lista_livro.remove(livro)
            print(f'Livro com ID {id_remover} removido com sucesso!')
            encontrado = True
            break #encerra loop
    if not encontrado:
        print('ID inválido. Livro não encontrado.')

#função principal com menu principal
def main():
    global id_global
    print('Bem-vindo à Livraria da Isadora Almeida')

    #loop até escolher usuário escolher encerrar programa
    while True:
        print('-' * 54)
        print('-' * 19, 'MENU PRINCIPAL', '-' * 19)
        print('Escolha uma opção:')
        print('1 - Cadastrar Livro')
        print('2 - Consultar Livro')
        print('3 - Remover Livro')
        print('4 - Sair')

        res = input('>>>')

        if res == '1':
            cadastrar_livro(id_global)
            id_global += 1

        elif res == '2':
            consultar_livro()

        elif res == '3':
            remover_livro()

        elif res == '4':
            print('Encerrando o programa...')
            break

        else:
            print('Opção inválida. Tente novamente.\n')

#programa principal
main()
