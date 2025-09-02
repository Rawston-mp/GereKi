from pydantic import BaseModel, Field
from typing import Optional, List


# --------- Cliente ----------
class ClienteIn(BaseModel):
    nome: str
    cpf_cnpj: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None


class ClienteOut(ClienteIn):
    id_cliente: int


# --------- Produto ----------
class ProdutoIn(BaseModel):
    descricao: str
    codigo_barras: Optional[str] = None
    unidade: str = "UN"
    pesavel: bool = False
    preco_venda: float = 0.0


class ProdutoOut(ProdutoIn):
    id_produto: int


# --------- Venda / Itens ----------
class VendaItemIn(BaseModel):
    id_produto: int
    quantidade: float = 1
    peso_lido: Optional[float] = None
    valor_unit: float
    desconto: float = 0.0


class VendaItemOut(BaseModel):
    id_venda_item: int
    id_produto: int
    quantidade: float
    peso_lido: Optional[float] = None
    valor_unit: float
    desconto: float
    total: float


class VendaOut(BaseModel):
    id_venda: int
    status: str
    total_itens: float = 0.0
    total_pago: float = 0.0


# --------- Pagamentos ----------
class PagamentoIn(BaseModel):
    forma: str = Field(description="Ex.: dinheiro | pix | cartao | fiado | outro")
    id_conta: Optional[int] = None
    valor: float


class PagamentoOut(BaseModel):
    id_pagamento: int
    id_venda: int
    forma: str
    valor: float
