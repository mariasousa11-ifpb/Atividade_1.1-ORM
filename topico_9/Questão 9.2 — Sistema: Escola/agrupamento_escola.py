from sqlalchemy import create_engine, func
from sqlalchemy.orm import Session
from modelos_escola import Aluno

engine = create_engine("sqlite:///escola.db", echo=True)

with Session(engine) as session:
    relatorio_turmas = (
        session.query(
            Aluno.turma_id,
            func.count(Aluno.id).label("total_alunos"),
        )
        .filter(Aluno.turma_id.isnot(None))
        .group_by(Aluno.turma_id)
        .having(func.count(Aluno.id) > 30)
        .all()
    )

    for turma_id, total in relatorio_turmas:
        print(f"Turma ID: {turma_id} | Total de Alunos: {total}")