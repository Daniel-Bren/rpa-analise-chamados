
import sqlite3
from pathlib import Path

caminho_banco = Path(__file__).parent / "rh.db"

conexao = sqlite3.connect(caminho_banco)
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS colaboradores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        matricula TEXT,
        nome TEXT,
        email TEXT,
        login_rede TEXT,
        gestor TEXT
    )
""")

# Limpa os registros anteriores
cursor.execute("DELETE FROM colaboradores")

dados = [
    ("001235", "mike delfino", "mikedelfino@ce.contoso.br", "mikedelfino", "CARLOS SOLIS"),
    ("003415", "tom escavo", "tomescavo@ce.contoso.br", "tomescavo", "GABRIELLE SOLIS"),
    ("002826", "lynete escavo", "lyneteescavo@ce.contoso.br", "lynetescavo", "REX VAN DER KAMP"),
    ("009999", "michael scott", "michael@ce.contoso.br", "michaelscott", "DAVID WALLACE"),
    ("009999", "DWIGHT SCHURTE", "dwight@ce.contoso.br", "dwightschrute", "MICHAEL SCOTT")
]

cursor.executemany("""
    INSERT INTO colaboradores
    (matricula, nome, email, login_rede, gestor)
    VALUES (?, ?, ?, ?, ?)
""", dados)

# Consultar colaboradores
cursor.execute("SELECT * FROM colaboradores")
colaboradores = cursor.fetchall()

for colaborador in colaboradores:
    print(colaborador)

# Consultar tabelas existentes
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""")

tabelas = cursor.fetchall()
print("Tabelas encontradas:", tabelas)

conexao.commit()
conexao.close()
