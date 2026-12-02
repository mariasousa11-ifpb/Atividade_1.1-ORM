from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modelos_loja import Produto, Categoria

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

with Session(engine) as session:
    produtos_com_categoria = (
        session.query(Produto.nome, Categoria.nome)
        .join(Categoria, Produto.categoria_id == Categoria.id)
        .all()
    )
    for prod_nome, cat_nome in produtos_com_categoria:
        print(f"Produto: {prod_nome} | Categoria: {cat_nome}")

    categorias_orfas = (
        session.query(Categoria)
        .outerjoin(Produto, Categoria.id == Produto.categoria_id)
        .filter(Produto.id.is_(None))
        .all()
    )
    print("Categorias órfãs (sem produtos):", categorias_orfas)

  