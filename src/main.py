from interacao_chamado import leitor_chamados
import json

def main():
    try:
        chamados = leitor_chamados("../data/websuporte/WS2027.json")
        print("Chamado lido com sucesso!")
        print(chamados)

    except FileNotFoundError as erro:
        print(f"falha: o arquivo nao foi encontrado. {erro}")

    except json.JSONDecodeError as erro:
        print(f"Falha: JSON invalido. {erro}")

    except OSError as erro:
        print(f"Falha ao acessar o arquivo {erro}")

if __name__ == "__main__":
    main()