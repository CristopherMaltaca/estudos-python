import sqlite3
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "banco_loja.db"

def conectar():
    return sqlite3.connect(DB_PATH)
def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            estoque INTEGER NOT NULL,
            tamanho TEXT NOT NULL,
            preco REAL NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS funcionarios(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cargo TEXT NOT NULL,
            vendas INTEGER NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id INTEGER,
            funcionario_id INTEGER,
            quantidade INTEGER,
            valor_total REAL,
            FOREIGN KEY (produto_id) REFERENCES produtos(id),
            FOREIGN KEY (funcionario_id) REFERENCES funcionarios(id)
        )
    """)
    conn.commit()
    conn.close()