# Api-Server.py using FastAPI

from fastapi import FastAPI, HTTPException
from typing import List, Tuple, Union

# Setup logging
import logging
logging.basicConfig(filename='api-server.log', level=logging.ERROR)

# import Euclid
from euclid import *

# --- Inicialização da Aplicação FastAPI ---
app = FastAPI(
    title="Motor de Recomendação Euclidiano",
    description="Um motor de recomendação simples usando filtragem colaborativa com distância euclidiana.",
    version="1.0.0",
)

# --- Funções Auxiliares e Tratamento de Erros ---
def handle_request(logic_function, base, key):
    """Handler genérico para realizar chamadas à lógica do euclid."""
    try:
        result = logic_function(base, key)
        if not result:
            raise HTTPException(status_code=404, detail=f"Nenhum resultado encontrado para o ID '{key}'")
        return result
    except KeyError:
        raise HTTPException(status_code=404, detail=f"ID '{key}' não encontrado na base de dados.")
    except Exception as e:
        logging.error(f"Erro ao processar a requisição para {key}: {e}")
        raise HTTPException(status_code=500, detail="Ocorreu um erro interno no servidor.")

# --- Endpoints da API ---

@app.get(
    "/similar/people/{peopleId}",
    tags=["Similaridade"],
    summary="Encontra pessoas similares",
    response_description="Uma lista de pessoas similares e suas pontuações de similaridade.",
)
def similar_people(peopleId: str):
    """
    Encontra pessoas com gostos similares a uma determinada pessoa.
    """
    return handle_request(getSimilares, basepeople, peopleId)

@app.get(
    "/similar/item/{itemId}",
    tags=["Similaridade"],
    summary="Encontra itens similares",
    response_description="Uma lista de itens similares e suas pontuações de similaridade.",
)
def similar_item(itemId: str):
    """
    Encontra itens similares a um determinado item.
    """
    return handle_request(getSimilares, baseitem, itemId)

@app.get(
    "/recommendation/people/{peopleId}",
    tags=["Recomendações"],
    summary="Obtém recomendações para uma pessoa",
    response_description="Uma lista de itens recomendados e suas pontuações previstas.",
)
def people_recommendation(peopleId: str):
    """
    Recomenda itens para uma determinada pessoa com base na filtragem colaborativa de usuários.
    """
    return handle_request(getRecomendacoesUsuario, basepeople, peopleId)

@app.get(
    "/recommendation/item/{itemId}",
    tags=["Recomendações"],
    summary="Obtém recomendações com base em um item",
    response_description="Uma lista de itens similares e suas pontuações.",
)
def item_recommendation(itemId: str):
    """
    Obtém itens similares a um determinado item. Este é um passo fundamental na filtragem colaborativa baseada em itens.
    """
    # A lógica original chama corretamente getSimilares para este endpoint.
    return handle_request(getSimilares, baseitem, itemId)

# --- Execução principal para desenvolvimento local ---
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5000)