
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("iam_lab.db")
usuario_atual = None


def conectar():
    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row
    return conexao


def preparar_banco():
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                senha TEXT NOT NULL,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                papel TEXT NOT NULL
            )
        """)

        quantidade = conexao.execute(
            "SELECT COUNT(*) FROM usuarios"
        ).fetchone()[0]

        if quantidade == 0:
            conexao.executemany("""
                INSERT INTO usuarios
                (username, senha, nome, email, papel)
                VALUES (?, ?, ?, ?, ?)
            """, [
                ("ana", "ana123", "Ana Souza",
                 "ana@lab.local", "usuario"),

                ("david", "david123", "David S",
                 "david@lab.local", "usuario"),

                ("carla", "carla123", "Carla Mendes",
                 "carla@lab.local", "admin")
            ])


def fazer_login(username, senha):
    with conectar() as conexao:
        consulta = f"""
            SELECT id, username, nome, email, papel
            FROM usuarios
            WHERE username = '{username}'
            AND senha = '{senha}'
        """

        return conexao.execute(consulta).fetchone()


def consultar_perfil(user_id):
    with conectar() as conexao:
        return conexao.execute("""
            SELECT id, username, nome, email, papel
            FROM usuarios
            WHERE id = ?
        """, (user_id,)).fetchone()


def alterar_papel(user_id, novo_papel):
    with conectar() as conexao:
        cursor = conexao.execute("""
            UPDATE usuarios
            SET papel = ?
            WHERE id = ?
        """, (novo_papel, user_id))

        return cursor.rowcount > 0


def exibir_usuario(usuario):
    if usuario is None:
        print("Usuário não encontrado.")
        return

    print("\nID:", usuario["id"])
    print("Usuário:", usuario["username"])
    print("Nome:", usuario["nome"])
    print("E-mail:", usuario["email"])
    print("Papel:", usuario["papel"])


def menu():
    global usuario_atual

    preparar_banco()

    print("================================")
    print("       SISTEMA IAM LAB")
    print("================================")

    while True:
        if usuario_atual is None:
            print("\n1. Login")
            print("0. Sair")

            opcao = input("Escolha: ")

            if opcao == "1":
                username = input("Usuário: ")
                senha = input("Senha: ")

                usuario = fazer_login(username, senha)

                if usuario:
                    usuario_atual = usuario
                    print("Bem-vindo(a),", usuario["nome"])
                else:
                    print("Credenciais inválidas.")

            elif opcao == "0":
                break

        else:
            print("\nUsuário:", usuario_atual["username"])
            print("Papel:", usuario_atual["papel"])

            print("\n1. Consultar perfil")
            print("2. Alterar papel de usuário")
            print("3. Logout")
            print("0. Encerrar")

            opcao = input("Escolha: ")

            if opcao == "1":
                try:
                    user_id = int(input("ID do perfil: "))
                    exibir_usuario(consultar_perfil(user_id))
                except ValueError:
                    print("ID inválido.")

            elif opcao == "2":
                try:
                    user_id = int(input("ID do usuário: "))
                    novo_papel = input("Novo papel: ")

                    if alterar_papel(user_id, novo_papel):
                        print("Papel alterado com sucesso.")
                    else:
                        print("Usuário não encontrado.")

                except ValueError:
                    print("ID inválido.")

            elif opcao == "3":
                usuario_atual = None
                print("Logout realizado.")

            elif opcao == "0":
                break


if __name__ == "__main__":
    menu()
