from sqlalchemy import Column, Integer, String, Numeric, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    codigo_barras = Column(String(30), unique=True, nullable=False)
    preco = Column(Numeric(10, 2), nullable=False)
    em_estoque = Column(Boolean, default=True)

    def __repr__(self):
        return (
            f"<Produto(id={self.id}, nome='{self.nome}', "
            f"preco={self.preco}, em_estoque={self.em_estoque})>"
        )

   