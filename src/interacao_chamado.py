from pathlib import Path
import json

identificador = "ws2027"

def leitor_chamados(caminho_arquivo):
    caminho = Path(caminho_arquivo)

    try:
        with caminho.open("r", encoding="utf-8") as json_file:
            chamados = json.load(json_file)

        return chamados

    except FileNotFoundError:
        raise

    except json.JSONDecodeError:
        raise

    except OSError:
        raise

def consultar_chamado(identificador):

    caminho = f"../data/websuporte/{identificador}.json"

    chamados= leitor_chamados(caminho)

    print(identificador)

    return chamados

def interpretar_respostas(chamado):
    dados_especificos = chamado["dados_especificos"]
    colaborador = chamado["colaborador"]
    usuario_gestor = chamado["gestor"]

    informacoes = {
        "nome": colaborador["nome"],
        "email": colaborador["email"],
        "matricula": colaborador["matricula"],
        "login_rede": colaborador["login_rede"],
        "gestor": usuario_gestor["nome"],
        "licenca": dados_especificos["licenca"],
        "empresa": dados_especificos["empresa"],
        "unidade": dados_especificos["unidade"],
        "perfil": dados_especificos["perfil"],
        "usuario_espelho": dados_especificos.get("usuario_espelho")
    }

    return informacoes

    print(dados_especificos["licenca"])
    print(dados_especificos["empresa"])

    return dados_especificos

# def registrar_historico():

# def atualizar_status():

chamado = consultar_chamado("WS2027")
informacoes = interpretar_respostas(chamado)

print(informacoes)