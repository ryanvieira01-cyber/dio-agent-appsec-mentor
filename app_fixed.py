"""
app_fixed.py - Versão corrigida de app.py.

Correção: consulta parametrizada (prepared statement). O driver DB-API
trata o valor como DADO, nunca como parte do comando SQL, eliminando
a injeção (mitiga CWE-89).
"""
import sqlite3


def criar_banco_teste():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'senha123')")
    conn.commit()
    return conn


def login(conn, usuario: str, senha: str) -> bool:
    cur = conn.cursor()
    # CORRIGIDO: placeholders (?) em vez de concatenação de string
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cur.execute(query, (usuario, senha))
    resultado = cur.fetchone()
    return resultado is not None


if __name__ == "__main__":
    conn = criar_banco_teste()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(conn, usuario, senha):
        print("Login bem-sucedido!")
    else:
        print("Usuário ou senha inválidos.")
