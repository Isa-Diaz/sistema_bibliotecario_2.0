import sqlite3

def conectar():
    return sqlite3.connect("biblioteca.db")

def create_table_livros():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros(
                   ISBN INTEGER PRIMARY KEY,
                   titulo TEXT,
                   autor TEXT,
                   ano INT,
                   genero TEXT,
                   quantidade INT
                )
        """)
    conexao.commit()
    conexao.close()

def create_table_usuarios():
   conexao = conectar()
   cursor = conexao.cursor()
   cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT 
                )
        """)
   conexao.commit()
   conexao.close()
   
def create_table_emprestimos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emprestimos(
                id_usuario INTEGER,
                ISBN INTEGER,
                quantidade_user INT,
                PRIMARY KEY (id_usuario, ISBN)
                
                   ) 
    """)
    conexao.commit()
    conexao.close()

def insert_livros(ISBN, titulo, autor, ano, genero, quantidade):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
         """INSERT INTO livros (ISBN, titulo, autor, ano, genero, quantidade)
           VALUES (?, ?, ?, ?, ?,? )""",
        (ISBN, titulo, autor, ano, genero, quantidade)
    )
    conexao.commit()
    conexao.close()

def insert_user(nome):
     
     conexao = conectar()
     cursor = conexao.cursor()
     cursor.execute(
         """INSERT INTO users (nome)
           VALUES (?)""",
        (nome,)
    )
     conexao.commit()
     user_id = cursor.lastrowid
     conexao.close()
     return user_id

def insert_emprestimos(id_usuario, ISBN, quantidade_user):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
         """INSERT INTO emprestimos (id_usuario, ISBN, quantidade_user)
           VALUES (?, ?, ?)""",
        (id_usuario, ISBN, quantidade_user)
    )
    conexao.commit()
    conexao.close()

def buscar_livros(ISBN):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM livros WHERE ISBN = ?", (ISBN,))
    linha = cursor.fetchone()
    conexao.close()
    return linha

def atualizar_livros(ISBN, titulo, autor, ano, genero, quantidade):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE livros
        SET titulo = ?, autor = ?, ano = ?, genero = ?, quantidade = ?
        WHERE ISBN = ?
        """,(titulo, autor, ano, genero, quantidade, ISBN))
    conexao.commit()
    conexao.close()

def buscar_user(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (id,))
    linha = cursor.fetchone()
    conexao.close()
    return linha
    
def buscar_emprestimo(id_usuario, ISBN):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM emprestimos WHERE ISBN = ? AND id_usuario = ? ", (ISBN, id_usuario))
    linha = cursor.fetchone()
    conexao.close()
    return linha

def atualizar_emprestimo(id_usuario, ISBN, quantidade_user):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE emprestimos
        SET  quantidade_user = ?
        WHERE ISBN = ? AND id_usuario = ?
        """,(  quantidade_user, ISBN, id_usuario,))
    conexao.commit()
    conexao.close()

def listar_users():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM users")
    linhas = cursor.fetchall()

    conexao.close()
    return linhas

def listar_livros():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM livros")
    linhas = cursor.fetchall()

    conexao.close()
    return linhas

def listar_emprestimos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM emprestimos")
    linhas = cursor.fetchall()
    conexao.close()
    return linhas

def deletar_emprestimos(ISBN, id_usuario):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM emprestimos WHERE ISBN = ? AND id_usuario = ?",(ISBN, id_usuario,))
    conexao.commit()
    conexao.close()