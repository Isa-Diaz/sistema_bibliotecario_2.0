from database import insert_livros, buscar_livros, atualizar_livros, buscar_user, insert_user, insert_emprestimos, buscar_emprestimo, atualizar_emprestimo, listar_livros, listar_users, deletar_emprestimos, listar_emprestimos


def adicionar_livros(titulo, autor, ano, genero, ISBN, qntd):
    result = buscar_livros(ISBN)
    if result == None:
        insert_livros(ISBN, titulo, autor, ano, genero, qntd)
        return "adicionado"
    else:
        qntd_estoque = result[5]
        qntd_nova = qntd_estoque + qntd
        atualizar_livros(ISBN, titulo, autor, ano, genero, qntd_nova)
        return "atualizado"

def cadastrar_usuario(nome):
   result = insert_user(nome)
   return result

def emprestar_livro(ID, ISBN, qntd_user):
    user = buscar_user(ID)
    livro = buscar_livros(ISBN)
    result = buscar_emprestimo(ID, ISBN)
    if user == None:
        return "1"
    elif livro == None:
        return "2"
    elif result != None:
        if livro[5] >= qntd_user:
            qntd_emprestimo = result[2]
            nova_qntd = qntd_emprestimo + qntd_user
            atualizar_emprestimo(ID, ISBN, nova_qntd)
            qntd_estoque = livro[5]
            qntd_nova = qntd_estoque - qntd_user
            titulo = livro[1]
            autor = livro[2]
            ano = livro[3]
            genero = livro[4]
            atualizar_livros(ISBN, titulo, autor, ano, genero, qntd_nova)
            return "3"
        else:
            return "4"

    else:
        if livro[5] >= qntd_user:
            qntd_antiga = livro[5]
            qntd_nova = qntd_antiga - qntd_user
            insert_emprestimos(ID, ISBN, qntd_user)
            titulo = livro[1]
            autor = livro[2]
            ano = livro[3]
            genero = livro[4]
            atualizar_livros(ISBN, titulo, autor, ano, genero, qntd_nova)
            return "5"
        else:
            return "4"
            
def devolver_livro(ID, ISBN, qntd_user):
    user = buscar_user(ID)
    livro = buscar_livros(ISBN)
    result = buscar_emprestimo(ID, ISBN)

    if user == None:
        return "1"
    elif livro == None:
        return "2"
    elif result == None:
        return "3"
    else:
        estoque = livro[5]
        titulo = livro[1]
        autor = livro[2]
        ano = livro[3]
        genero = livro[4]
        qntd_alugada = result[2]

        if qntd_user > qntd_alugada:
            return "4"

        nova_qntd_alugada = qntd_alugada - qntd_user
        novo_estoque = estoque + qntd_user

        atualizar_livros(ISBN, titulo, autor, ano, genero, novo_estoque)

        if nova_qntd_alugada == 0:
            deletar_emprestimos(ISBN, ID)
            return "5"
        else:
            atualizar_emprestimo(ID, ISBN, nova_qntd_alugada)
            return "5"

def listar_livros_service():
    livros = listar_livros() 
    exibicao = []

    for item in livros:
        ISBN = item[0]
        titulo = item[1]
        autor = item[2]
        ano = item[3]
        genero = item[4]
        quantidade = item[5]

        texto = f"\033[36m{ISBN}\033[0m - {titulo} | Autor: {autor} | Exemplares disponiveis: {quantidade}"
        exibicao.append(texto)

    return exibicao

def listar_users_service():
        users = listar_users() 
        exibicao = []
        for user in users:
            ID = user[0]
            nome = user[1]
            texto = f"\033[36mID:\033[0m {ID} | \033[35mNome:\033[0m {nome}"
            exibicao.append(texto)
        return exibicao


def listar_emprestimos_service():
    emprestimos = listar_emprestimos()
    exibicao = []

    for item in emprestimos:
        id_usuario = item[0]
        ISBN = item[1]
        quantidade_user = item[2]
        
        texto = f"\033[35mID:\033[0m {id_usuario} | \033[36mISBN:\033[0m {ISBN} | Livros alugados: {quantidade_user}"
        
        exibicao.append(texto)

    return exibicao

