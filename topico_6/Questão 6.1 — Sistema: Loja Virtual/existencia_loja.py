from sqlalchemy import create_engine, exists
from sqlalchemy.orm import Session
from modelos_loja import Produto

engine = create_engine("sqlite:///loja_virtual.db", echo=True)
categoria_alvo_id = 1

with Session(engine) as session:
    possui_produtos = session.query(
        exists().where(Produto.categoria_id == categoria_alvo_id)
    ).scalar()

    if possui_produtos:
        print(f"A categoria {categoria_alvo_id} possui produtos associados.")
    else:
        print(f"A categoria {categoria_alvo_id} NÃO possui produtos associados.")




