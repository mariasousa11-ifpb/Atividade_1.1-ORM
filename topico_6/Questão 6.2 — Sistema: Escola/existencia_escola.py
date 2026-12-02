from sqlalchemy import create_engine, exists
from sqlalchemy.orm import Session
from modelos_escola import Aluno

engine = create_engine("sqlite:///escola.db", echo=True)
turma_alvo_id = 5

with Session(engine) as session:
    tem_alunos = session.query(
        exists().where(Aluno.turma_id == turma_alvo_id)
    ).scalar()

    if tem_alunos:
        print(f"Sim, há alunos matriculados na turma {turma_alvo_id}.")
    else:
        print(f"Não há alunos matriculados na turma {turma_alvo_id}.")