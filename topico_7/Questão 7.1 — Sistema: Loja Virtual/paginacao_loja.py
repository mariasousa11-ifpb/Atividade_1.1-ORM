from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modelos_loja import Produto

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

with Session(engine) as session:
    total_produtos = session.query(Produto).count()
    print(f"Total de produtos cadastrados: {total_produtos}")

    categorias_distintas = session.query(Produto.categoria_id).distinct().all()
    print("IDs de categorias distintas em uso:", [c[0] for c in categorias_distintas])

    pagina = 2
    tamanho_pagina = 5
    deslocamento = (pagina - 1) * tamanho_pagina

    produtos_paginados = (
        session.query(Produto)
        .order_by(Produto.preco.desc())
        .limit(tamanho_pagina)
        .offset(deslocamento)
        .all()
    )
    print(f"Produtos da página {pagina}:", produtos_paginados)

  