from service import cadastrar_usuario,adicionar_livros,emprestar_livro, devolver_livro, listar_livros_service, listar_users_service, listar_emprestimos_service

def tela_adcionar_users():
    add = "S"
    while add == "S":
        print("\n\033[35m-------Cadastro de Usuário-------\033[0m")

        nome = input("Qual o nome do usuário? \nEscreva aqui: ")
        id_gerado = cadastrar_usuario(nome)
        print("\033[32mUsuario cadastrado com sucesso\033[0m")
        print(f"\033[35mSeja bem-vindo(a):\033[0m {nome}, seu Id é \033[35m{id_gerado}\033[0m")
        add = input("\033[36mQuer cadastrar outro usuário? (S / N): \033[0m")
        add = add.upper()
    
def tela_adcionar_livros():
    add = "S"
    while add == "S":
        print("\n\033[35m-------Cadastro de Livros-------\033[0m")

        titulo = input("Qual o título do livro? \nEscreva aqui: ")
        autor = input("Qual o nome do autor? \nEscreva aqui: ")

        ano = ler_int("Qual o ano desse livro? \nEscreva aqui: ")
        ISBN = ler_int("Qual o ISBN do livro? \nEscreva aqui: ")
        genero = input("Qual é o gênero desse livro? \nEscreva aqui: ")
        quantidade = ler_int("Quantos exemplares quer adicionar? \nEscreva aqui: ")

        result = adicionar_livros(titulo, autor, ano, genero, ISBN, quantidade)

        if result == "atualizado":
            print(f"\033[36mO livro {titulo} do autor {autor} já existia.\nAtualizando estoque...\033[0m")
        else:
            print(f"\033[36mO livro {titulo} do autor {autor} foi adicionado com sucesso!\033[0m")

        add = input("\033[36mQuer cadastrar outro livro? (S/N): \033[0m").upper()

def tela_alugar_livro():
    add = "S"
    while add == "S":
        print("\n\033[35m-------Alugar Livros-------\033[0m")

        ID = ler_int("Qual o seu ID: \nEscreva aqui:")
        ISBN = ler_int("Qual o ISBN do livro que quer alugar?: \nEscreva aqui:")
        qntd_user = ler_int("Quantos exemplares quer alugar? \n Escreva aqui: ")
        result = emprestar_livro(ID, ISBN, qntd_user)
        if result == "1":
            print("\033[31mUsuario não encontrado\033[0m")
            break
        elif result == "2":
            print("\033[31mLivro não encontrado\033[0m")
            break
        elif result == "3":
            print("\033[35mAluguel de livro já registrado\033[0m")
            print("\033[32mAtualizando nova quantidade de exemplares...\033[0m")
        elif result == "4":
            print("\033[31mSem estoque\033[0m")
        elif result == "5":
            print("\033[32mSucesso: Livro liberado\033[0m")
            print("\033[35mRespeite o prazo de 1 mês para a devolução\033[0m")
        add = input("\033[36mQuer alugar outro livro? (S/N): \033[0m").upper()

def tela_devolver_livro():
    add = "S"
    while add == "S":
        print("\n\033[35m-------Devolução de Livros-------\033[0m")

        ID = ler_int("Qual o seu ID: \nEscreva aqui:")
        ISBN = ler_int("Qual o ISBN do livro que quer devolver?: \nEscreva aqui:")
        qntd_user = ler_int("Quantos exemplares quer devolver? \n Escreva aqui: ")
        result = devolver_livro(ID, ISBN, qntd_user)
        if result == "1":
            print("\033[31mUsuario não encontrado\033[0m")
        elif result == "2":
            print("\033[31mLivro não encontrado\033[0m")
        elif result == "3":
            print("\033[31mError: Sem historico de aluguel\033[0m")
        elif result == "4":
            print("\033[31mError: Quantidade devolvida maior que a alugada\033[0m")
        elif result == "5":
            print("\033[32mSucesso: Livro devolvido com sucesso\033[0m")
        add = input("\033[36mQuer cadastrar outro livro? (S/N): \033[0m").upper()

def ler_int(pergunta):
    while True:
        try:
            valor = int(input(pergunta))
            return valor
        except ValueError:
            print("\033[31mValor inválido! Digite apenas números.\033[0m")

def tela_listar_livros():
    livros_formatados = listar_livros_service()

    print("\n\033[34m--- Catálogo de Livros ---\033[0m")
    for linha in livros_formatados:
        print(linha)
    input("\nPressione ENTER para voltar ao menu:")

def tela_listar_user():
    usuarios = listar_users_service()
    print("\n\033[34m--- Catálogo de Usuarios ---\033[0m")
    for linha in usuarios:
        print(linha)
    input("\nPressione ENTER para voltar ao menu:")
     
def tela_listar_emprestimos():
    emprestimos = listar_emprestimos_service()
    print("\n\033[34m--- Catálogo de Emprestimos ---\033[0m")
    for linha in emprestimos:
        print(linha)
    input("\n\033[37mPressione ENTER para voltar ao menu:\033[0m")
