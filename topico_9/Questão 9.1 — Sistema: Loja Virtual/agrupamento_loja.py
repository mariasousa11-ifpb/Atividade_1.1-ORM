from sqlalchemy import create_engine, func
from sqlalchemy.orm import Session
from modelos_loja import Produto

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

with Session(engine) as session:
    relatorio = (
        session.query(
            Produto.categoria_id,
            func.avg(Produto.preco).label("preco_medio"),
            func.count(Produto.id).label("total_produtos"),
        )
        .filter(Produto.em_estoque.is_(True))
        .group_by(Produto.categoria_id)
        .having(func.avg(Produto.preco) > 250.00)
        .all()
    )

    for cat_id, media, total in relatorio:
        print(f"Categoria ID: {cat_id} | Preço Médio: R$ {media:.2f} | Estocados: {total}")

   