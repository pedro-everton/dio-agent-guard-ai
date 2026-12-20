import hashlib
import os
import sqlite3


def hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    chave = hashlib.scrypt(senha.encode("utf-8"), salt=salt, n=16384, r=8, p=1)
    return salt, chave


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, salt BLOB, senha_hash BLOB)"
    )
    salt, senha_hash = hash_senha("segredo123")
    cursor.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        ("admin", salt, senha_hash),
    )
    conn.commit()
    return conn


def login(conn, usuario: str, senha: str):
    cursor = conn.cursor()
    # Query parametrizada: os valores são tratados estritamente como dados, nunca como SQL
    cursor.execute(
        "SELECT id, usuario, salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    )
    registro = cursor.fetchone()
    if not registro:
        return None

    user_id, nome_usuario, salt, senha_hash_armazenada = registro
    _, senha_hash_informada = hash_senha(senha, salt=salt)

    if senha_hash_informada == senha_hash_armazenada:
        return (user_id, nome_usuario)
    return None


if __name__ == "__main__":
    conexao = criar_banco()
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")

    resultado = login(conexao, user_input, pass_input)
    if resultado:
        print("Login realizado com sucesso!", resultado)
    else:
        print("Usuário ou senha inválidos.")
