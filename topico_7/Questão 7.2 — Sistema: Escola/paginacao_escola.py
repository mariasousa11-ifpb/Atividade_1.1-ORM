from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modelos_escola import Aluno

engine = create_engine("sqlite:///escola.db", echo=True)

with Session(engine) as session:
    total_alunos = session.query(Aluno).count()
    print(f"Total de alunos matriculados: {total_alunos}")

    alunos_ordenados = session.query(Aluno).order_by(Aluno.nome.asc()).all()
    print("Alunos em ordem alfabética:", alunos_ordenados)

    pagina_atual = 3
    tamanho_pagina = 10
    offset_dinamico = (pagina_atual - 1) * tamanho_pagina

    alunos_pagina_3 = (
        session.query(Aluno)
        .order_by(Aluno.nome.asc())
        .offset(offset_dinamico)
        .limit(tamanho_pagina)
        .all()
    )
    print(f"Alunos da página {pagina_atual}:", alunos_pagina_3)