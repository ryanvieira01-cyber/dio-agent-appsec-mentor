"""
app.py - Exemplo DELIBERADAMENTE vulnerável, só para fins didáticos.
NUNCA use este padrão de código em produção.

Login que monta a query SQL concatenando a entrada do usuário
diretamente na string -> vulnerável a SQL Injection (CWE-89 / OWASP A03:2021).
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
    # VULNERÁVEL: concatenação direta da entrada do usuário na query
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cur.execute(query)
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
