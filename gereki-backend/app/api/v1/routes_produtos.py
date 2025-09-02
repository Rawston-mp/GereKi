from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ...db import get_db, Base, engine
from ... import models
from ...schemas import ProdutoIn, ProdutoOut
router = APIRouter(prefix="/produtos", tags=["Produtos"])
Base.metadata.create_all(bind=engine)
@router.post("", response_model=ProdutoOut)
def create_produto(payload: ProdutoIn, db: Session = Depends(get_db)):
    p = models.Produto(**payload.model_dump())
    db.add(p); db.commit(); db.refresh(p)
    return ProdutoOut(id_produto=p.id_produto, descricao=p.descricao, codigo_barras=p.codigo_barras, unidade=p.unidade, pesavel=p.pesavel, preco_venda=float(p.preco_venda or 0), ativo=p.ativo)
@router.get("", response_model=list[ProdutoOut])
def list_produtos(db: Session = Depends(get_db)):
    rows = db.query(models.Produto).order_by(models.Produto.id_produto.desc()).all()
    return [ProdutoOut(id_produto=r.id_produto, descricao=r.descricao, codigo_barras=r.codigo_barras, unidade=r.unidade, pesavel=r.pesavel, preco_venda=float(r.preco_venda or 0), ativo=r.ativo) for r in rows]
