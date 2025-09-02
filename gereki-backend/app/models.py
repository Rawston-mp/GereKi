from __future__ import annotations
from sqlalchemy import String, Integer, Numeric, Boolean, ForeignKey, Text, CheckConstraint, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .db import Base
class Cliente(Base):
    __tablename__ = "cliente"
    id_cliente: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(Text, nullable=False)
    cpf_cnpj: Mapped[str | None] = mapped_column(String(18), unique=True)
    telefone: Mapped[str | None] = mapped_column(Text)
    email: Mapped[str | None] = mapped_column(Text)
    criado_em: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
class Comanda(Base):
    __tablename__ = "comanda"
    id_comanda: Mapped[int] = mapped_column(Integer, primary_key=True)
    numero: Mapped[int] = mapped_column(Integer, unique=True, nullable=False)
    codigo_barras: Mapped[str] = mapped_column(Text, unique=True, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False, default="livre")
    criado_em: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        CheckConstraint("numero BETWEEN 1 AND 100", name="ck_comanda_numero_1_100"),
        CheckConstraint("status in ('livre','em_uso','fechada','bloqueada','perdida')", name="ck_comanda_status"),
    )
class Produto(Base):
    __tablename__ = "produto"
    id_produto: Mapped[int] = mapped_column(Integer, primary_key=True)
    descricao: Mapped[str] = mapped_column(Text, nullable=False)
    codigo_barras: Mapped[str | None] = mapped_column(Text, unique=True)
    unidade: Mapped[str] = mapped_column(Text, nullable=False, default="UN")
    pesavel: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    preco_venda: Mapped[float] = mapped_column(Numeric(12,2), nullable=False, default=0)
    ativo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
class Venda(Base):
    __tablename__ = "venda"
    id_venda: Mapped[int] = mapped_column(Integer, primary_key=True)
    id_comanda: Mapped[int | None] = mapped_column(ForeignKey("comanda.id_comanda"))
    status: Mapped[str] = mapped_column(Text, nullable=False, default="aberta")
    observacao: Mapped[str | None] = mapped_column(Text)
    itens = relationship("VendaItem", back_populates="venda", cascade="all, delete-orphan")
class VendaItem(Base):
    __tablename__ = "venda_item"
    id_venda_item: Mapped[int] = mapped_column(Integer, primary_key=True)
    id_venda: Mapped[int] = mapped_column(ForeignKey("venda.id_venda"))
    id_produto: Mapped[int] = mapped_column(ForeignKey("produto.id_produto"))
    quantidade: Mapped[float] = mapped_column(Numeric(14,3), nullable=False, default=1)
    peso_lido: Mapped[float | None] = mapped_column(Numeric(14,3))
    valor_unit: Mapped[float] = mapped_column(Numeric(12,2), nullable=False, default=0)
    desconto: Mapped[float] = mapped_column(Numeric(12,2), nullable=False, default=0)
    total: Mapped[float] = mapped_column(Numeric(12,2), nullable=False, default=0)
    venda = relationship("Venda", back_populates="itens")
