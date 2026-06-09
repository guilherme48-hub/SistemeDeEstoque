

import json
from pathlib import Path

from produto import Produto


ARQUIVO_DADOS = Path("dados_produtos.json")


def salvar_produtos(produtos, caminho=ARQUIVO_DADOS):
    
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump([produto.to_dict() for produto in produtos], arquivo, indent=4, ensure_ascii=False)


def carregar_produtos(caminho=ARQUIVO_DADOS):
    
    if not Path(caminho).exists():
        return []

    with open(caminho, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    return [Produto.from_dict(item) for item in dados]
