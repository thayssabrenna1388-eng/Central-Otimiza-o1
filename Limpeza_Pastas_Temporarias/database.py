import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "instance" / "limpeza.db"

def conectar():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS operacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                removidos INTEGER NOT NULL,
                bytes_liberados INTEGER NOT NULL,
                falhas INTEGER NOT NULL
            )
        """)

def registrar_operacao(resultado):
    with conectar() as conn:
        conn.execute("INSERT INTO operacoes (data, removidos, bytes_liberados, falhas) VALUES (?, ?, ?, ?)",
                     (datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                      resultado["removidos"], resultado["bytes"], resultado["falhas"]))

def listar_historico():
    with conectar() as conn:
        return conn.execute("SELECT * FROM operacoes ORDER BY id DESC LIMIT 100").fetchall()

def resumo_historico():
    with conectar() as conn:
        row = conn.execute("SELECT COUNT(*) AS operacoes, COALESCE(SUM(removidos),0) AS removidos, COALESCE(SUM(bytes_liberados),0) AS bytes FROM operacoes").fetchone()
        return dict(row)
