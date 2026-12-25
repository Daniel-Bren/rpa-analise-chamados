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

# def interpretar_respostas():

# def registrar_historico():

# def atualizar_status():

chamado = consultar_chamado("WS2028")

print(chamado)