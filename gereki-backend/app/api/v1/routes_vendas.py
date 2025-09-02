from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.db.session import get_db
from app.models.models import Venda, Comanda, VendaItem, Produto, Pagamento
from app.schemas import VendaItemIn, PagamentoIn

# Use o prefixo abaixo para aparecer como /api/v1/vendas no Swagger.
# Se suas outras rotas estiverem sem /api/v1, pode trocar para apenas "/vendas".
router = APIRouter(prefix="/api/v1/vendas", tags=["Vendas"])


# ---------- Helpers internos ----------
def _total_itens(db: Session, id_venda: int) -> float:
    q = db.query(func.coalesce(func.sum(VendaItem.total), 0)).filter(VendaItem.id_venda == id_venda)
    return float(q.scalar() or 0.0)


def _total_pago(db: Session, id_venda: int) -> float:
    q = db.query(func.coalesce(func.sum(Pagamento.valor), 0)).filter(Pagamento.id_venda == id_venda)
    return float(q.scalar() or 0.0)


# ---------- Criar venda ----------
@router.post("")
def abrir_venda(comanda_numero: int, db: Session = Depends(get_db)):
    """
    Abre uma venda para a comanda informada (que deve estar 'em_uso').
    """
    comanda = db.execute(select(Comanda).where(Comanda.numero == comanda_numero)).scalar_one_or_none()
    if not comanda:
        raise HTTPException(status_code=404, detail="Comanda não encontrada")
    if comanda.status != "em_uso":
        raise HTTPException(status_code=400, detail=f"Comanda não está em uso (status={comanda.status})")

    v = Venda(id_comanda=comanda.id_comanda, status="aberta")
    db.add(v)
    db.commit()
    db.refresh(v)
    return {"id_venda": v.id_venda, "status": v.status, "comanda": comanda.numero}


# ---------- Adicionar item ----------
@router.post("/{id_venda}/itens")
def adicionar_item(id_venda: int, body: VendaItemIn, db: Session = Depends(get_db)):
    """
    Adiciona um item à venda. Para produtos pesáveis, informe peso_lido.
    total_item = (peso_lido ou quantidade) * valor_unit - desconto
    """
    venda = db.get(Venda, id_venda)
    if not venda:
        raise HTTPException(status_code=404, detail="Venda não encontrada")
    if venda.status != "aberta":
        raise HTTPException(status_code=400, detail="Venda não está aberta")

    prod = db.get(Produto, body.id_produto)
    if not prod:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    base_qt = body.peso_lido if body.peso_lido is not None else body.quantidade
    total = base_qt * body.valor_unit - body.desconto

    item = VendaItem(
        id_venda=id_venda,
        id_produto=body.id_produto,
        quantidade=body.quantidade,
        peso_lido=body.peso_lido,
        valor_unit=body.valor_unit,
        desconto=body.desconto,
        total=total,
    )
    db.add(item)
    db.commit()

    return {
        "detail": "Item adicionado",
        "total_item": float(total),
        "total_venda": _total_itens(db, id_venda),
    }


# ---------- Registrar pagamento ----------
@router.post("/{id_venda}/pagamentos")
def adicionar_pagamento(id_venda: int, body: PagamentoIn, db: Session = Depends(get_db)):
    """
    Registra um pagamento para a venda. Calcula faltante e troco após registrar.
    """
    venda = db.get(Venda, id_venda)
    if not venda:
        raise HTTPException(status_code=404, detail="Venda não encontrada")
    if venda.status != "aberta":
        raise HTTPException(status_code=400, detail="Venda não está aberta")

    if body.valor <= 0:
        raise HTTPException(status_code=400, detail="Valor do pagamento deve ser > 0")

    db.add(Pagamento(id_venda=id_venda, forma=body.forma, id_conta=body.id_conta, valor=body.valor))
    db.commit()

    total = _total_itens(db, id_venda)
    pago = _total_pago(db, id_venda)
    faltante = max(0.0, total - pago)
    troco = max(0.0, pago - total)

    return {
        "detail": "Pagamento registrado",
        "total_itens": total,
        "total_pago": pago,
        "faltante": round(faltante, 2),
        "troco": round(troco, 2),
    }


# ---------- Fechar venda ----------
@router.post("/{id_venda}/fechar")
def fechar_venda(id_venda: int, db: Session = Depends(get_db)):
    """
    Fecha a venda se total_pago >= total_itens. Fecha a comanda vinculada.
    """
    venda = db.get(Venda, id_venda)
    if not venda:
        raise HTTPException(status_code=404, detail="Venda não encontrada")
    if venda.status != "aberta":
        raise HTTPException(status_code=400, detail=f"Venda já está {venda.status}")

    total = _total_itens(db, id_venda)
    pago = _total_pago(db, id_venda)
    if pago + 1e-6 < total:  # pequena tolerância
        raise HTTPException(status_code=400, detail=f"Pagamento insuficiente. Falta {round(total - pago, 2)}")

    venda.status = "fechada"
    if venda.id_comanda:
        c = db.get(Comanda, venda.id_comanda)
        if c:
            c.status = "fechada"
    db.commit()

    return {
        "detail": "Venda fechada",
        "id_venda": id_venda,
        "total_itens": total,
        "total_pago": pago,
        "troco": round(max(0.0, pago - total), 2),
    }
