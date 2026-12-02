from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modelos_loja import Produto

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

with Session(engine) as session:
    consulta_base = session.query(Produto).filter(Produto.em_estoque.is_(True))

    consulta_black_friday = consulta_base.add_columns(
        (Produto.preco * 0.85).label("preco_promocional")
    )

    for produto, preco_promo in consulta_black_friday.all():
        print(
            f"Produto: {produto.nome} | "
            f"Original: R$ {produto.preco:.2f} | "
            f"Black Friday: R$ {preco_promo:.2f}"
        )