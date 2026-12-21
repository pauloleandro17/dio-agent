"""Exemplo intencionalmente inseguro, apenas SQLite em memória."""
import sqlite3

def login(usuario, senha):
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
        db.execute("INSERT INTO usuarios VALUES (?, ?)", ("aluno", "demo"))
        consulta = "SELECT nome FROM usuarios WHERE nome = '" + usuario + "' AND senha = '" + senha + "'"
        return db.execute(consulta).fetchone() is not None

if __name__ == "__main__":
    print("Login fictício:", login("aluno", "demo"))
