from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from ...db import get_db, Base, engine
from ... import models
from ...schemas import ComandaOpenIn, ComandaOut
router = APIRouter(prefix="/comandas", tags=["Comandas"])
Base.metadata.create_all(bind=engine)
@router.post("/seed-100", response_model=list[ComandaOut])
def seed_comandas(db: Session = Depends(get_db)):
    created = []
    for n in range(1, 101):
        exists = db.execute(select(models.Comanda).where(models.Comanda.numero == n)).scalar_one_or_none()
        if exists: 
            continue
        c = models.Comanda(numero=n, codigo_barras=f"CMD{n:03d}", status="livre")
        db.add(c); created.append(c)
    db.commit()
    return [ComandaOut(id_comanda=c.id_comanda, numero=c.numero, codigo_barras=c.codigo_barras, status=c.status) for c in db.query(models.Comanda).all()]
@router.post("/abrir", response_model=ComandaOut)
def abrir_comanda(payload: ComandaOpenIn, db: Session = Depends(get_db)):
    c = db.execute(select(models.Comanda).where(models.Comanda.numero == payload.numero)).scalar_one_or_none()
    if not c:
        raise HTTPException(status_code=404, detail="Comanda não encontrada")
    if c.status != "livre":
        raise HTTPException(status_code=409, detail=f"Comanda com status {c.status}")
    c.status = "em_uso"; db.commit(); db.refresh(c)
    return ComandaOut(id_comanda=c.id_comanda, numero=c.numero, codigo_barras=c.codigo_barras, status=c.status)
@router.post("/{numero}/fechar", response_model=ComandaOut)
def fechar_comanda(numero: int, db: Session = Depends(get_db)):
    c = db.execute(select(models.Comanda).where(models.Comanda.numero == numero)).scalar_one_or_none()
    if not c:
        raise HTTPException(status_code=404, detail="Comanda não encontrada")
    c.status = "fechada"; db.commit(); db.refresh(c)
    return ComandaOut(id_comanda=c.id_comanda, numero=c.numero, codigo_barras=c.codigo_barras, status=c.status)
