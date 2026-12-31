import sqlite3
from pathlib import Path

diretorio_projeto = Path(__file__).resolve().parent.parent

caminho_banco = diretorio_projeto / "database" / "rh.db"

def conectar_rh():
    conexao = sqlite3.connect(caminho_banco)
    return conexao

conexao = conectar_rh()

def consultar_colaborador(matricula):
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT *
        FROM colaboradores
        WHERE matricula = ?
    """, (matricula,))

    resultado = cursor.fetchall()
    conexao.close()

    if len(resultado) == 0:
        return {
            "status": "NAO_ENCONTRADO",
            "dados": None
        }

    elif len(resultado) == 1:
        return {
            "status": "ENCONTRADO",
            "dados": {
                "id": resultado[0][0],
                "matricula": resultado[0][1],
                "nome": resultado[0][2],
                "email": resultado[0][3],
                "login_rede": resultado[0][4],
                "gestor": resultado[0][5]
            }
        }

    else:
        return {
            "status": "DUPLICADO",
            "dados": None
        }

def consolidar_dados(informacoes):
    dados_colaborador = informacoes["matricula", "nome", "email", "login_rede", "gestor"]
    dados_chamado = consultar_colaborador["licenca", "empresa", "unidade", "perfil", "usuario_espelho"]

    return dados_colaborador, dados_chamado
