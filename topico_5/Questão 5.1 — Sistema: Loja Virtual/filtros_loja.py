from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modelos_loja import Produto

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

with Session(engine) as session:
    disponiveis = session.query(Produto).filter_by(em_estoque=True).all()
    print("Produtos em estoque:", disponiveis)

    produtos_gamer = (
        session.query(Produto)
        .filter(Produto.preco > 100.00, Produto.nome.ilike("%Gamer%"))
        .all()
    )
    print("Produtos Gamer acima de R$ 100,00:", produtos_gamer)


    