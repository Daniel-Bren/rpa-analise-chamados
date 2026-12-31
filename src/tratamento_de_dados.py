import sqlite3
from pathlib import Path

diretorio_projeto = Path(__file__).resolve().parent.parent

caminho_banco = diretorio_projeto / "database" / "rh.db"

def conectar_rh():
    conexao = sqlite3.connect(caminho_banco)
    return conexao

conexao = conectar_rh()

def consultar_colaborador(matricula):
    conexao = conectar_rh()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT *
        FROM colaboradores
        WHERE matricula = ?
    """, (matricula,))

    resultado = cursor.fetchall()

    conexao.close()

    return resultado

colaborador = consultar_colaborador("001235")

print(colaborador)