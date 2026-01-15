from interface import tela_adcionar_users,tela_adcionar_livros,tela_alugar_livro, tela_devolver_livro, tela_listar_user, tela_listar_livros,tela_listar_emprestimos
from database import create_table_livros, create_table_usuarios, create_table_emprestimos

create_table_livros()
create_table_usuarios()
create_table_emprestimos()

import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":
    while True:
        limpar_tela()
        print("\n\033[35m----------- Bem-vindo à Biblioteca Virtual ----------\033[0m")

        print("\n\033[35m O que você quer fazer hoje?\033[0m")
        
        escolha = input("\n1 — Cadastrar usuário \n2 — Cadastrar livro\n3 — Alugar livro\n4 — Devolver livro\n5 — Listar usuários\n6 — Catalogo livros\n7 - Lista de Emprestimos \n0 — Sair\n\033[36mDigite aqui: \033[0m")

        if escolha == "1":
            limpar_tela()
            tela_adcionar_users()

        if  escolha == "2":
            limpar_tela()
            tela_adcionar_livros()

        if  escolha == "3":
            limpar_tela()
            tela_alugar_livro()

        if  escolha == "4":
            limpar_tela()
            tela_devolver_livro()

        if  escolha == "5":
            limpar_tela()
            tela_listar_user()
           
            

        if  escolha == "6":
            limpar_tela()
            tela_listar_livros()
           

        if  escolha == "7":
            limpar_tela()
            tela_listar_emprestimos()
            
        
        if escolha == "0":
            limpar_tela()
            print("\033[35mAté a proxima...\033[0m")
            break



    
