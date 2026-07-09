from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="API de Produtos")


class Produto(BaseModel):
    nome: str = Field(..., min_length=1)
    preco: float = Field(..., gt=0)
    em_estoque: bool = True


produtos_db: List[Produto] = []


@app.get("/")
def raiz() -> dict:
    return {"status": "ok"}


@app.get("/saudacao/{nome}")
def saudacao(nome: str) -> dict:
    return {"mensagem": f"Olá, {nome}!"}


@app.post("/produtos", status_code=201)
def criar_produto(produto: Produto) -> dict:
    produtos_db.append(produto)
    produto_data = produto.model_dump() if hasattr(produto, "model_dump") else produto.dict()
    return {**produto_data, "mensagem": "Produto cadastrado com sucesso"}


@app.get("/produtos")
def listar_produtos() -> List[Produto]:
    return produtos_db


@app.get("/produtos/{indice}")
def obter_produto(indice: int) -> Produto:
    if indice < 0 or indice >= len(produtos_db):
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produtos_db[indice]
