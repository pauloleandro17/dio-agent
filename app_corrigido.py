"""Demonstração de parametrização; não é autenticação de produção."""
import sqlite3

def login(usuario, senha):
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
        db.execute("INSERT INTO usuarios VALUES (?, ?)", ("aluno", "demo"))
        return db.execute("SELECT nome FROM usuarios WHERE nome = ? AND senha = ?", (usuario, senha)).fetchone() is not None

if __name__ == "__main__":
    print("Login fictício:", login("aluno", "demo"))
