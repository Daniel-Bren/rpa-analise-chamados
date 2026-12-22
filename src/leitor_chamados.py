from pathlib import Path
import json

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
