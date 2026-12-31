import sqlite3
from pathlib import Path

from interacao_chamado import consultar_chamado, interpretar_respostas

chamado = consultar_chamado("WS2027")
informacoes = interpretar_respostas(chamado)


diretorio_projeto = Path(__file__).resolve().parent.parent

caminho_banco = diretorio_projeto / "database" / "rh.db"

def conectar_rh():  #banco ficticio apenas para testes
    conexao = sqlite3.connect(caminho_banco)

    return conexao

def consultar_colaborador(matricula): #ideia de criar a consulta direta no sistema corporativo afim de consolidar os dados inforrmados com os dados reais do colaborador
    conexao = conectar_rh()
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

def consolidar_dados(informacoes): #consolidando dados do banco corporativo com informacoes fornecidas no chamado
    matricula = informacoes["matricula"]
    consulta = consultar_colaborador(matricula)

    if consulta["status"] == "ENCONTRADO":
        dados_colaborador = {
            "matricula": consulta["dados"]["matricula"],
            "nome": consulta["dados"]["nome"],
            "email": consulta["dados"]["email"],
            "login_rede": consulta["dados"]["login_rede"],
            "gestor": consulta["dados"]["gestor"]
        }

        dados_chamado = {
            "licenca": informacoes["licenca"],
            "empresa": informacoes["empresa"],
            "unidade": informacoes["unidade"],
            "perfil": informacoes["perfil"],
            "usuario_espelho": informacoes.get("usuario_espelho","")
        }



        return dados_colaborador, dados_chamado

if __name__ == "__main__":
    chamado = consultar_chamado("WS2027")
    informacoes = interpretar_respostas(chamado)

    dados_solicitacao = consolidar_dados(informacoes)

    print(dados_solicitacao)