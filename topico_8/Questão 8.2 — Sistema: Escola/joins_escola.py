from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from modelos_escola import Aluno, Turma

engine = create_engine("sqlite:///escola.db", echo=True)

with Session(engine) as session:
    alunos_e_turmas = (
        session.query(Aluno.nome, Turma.nome_turma)
        .outerjoin(Turma, Aluno.turma_id == Turma.id)
        .all()
    )
    for aluno_nome, turma_nome in alunos_e_turmas:
        print(f"Aluno: {aluno_nome} | Turma: {turma_nome or 'Sem Turma'}")

    alunos_sem_turma = (
        session.query(Aluno)
        .outerjoin(Turma, Aluno.turma_id == Turma.id)
        .filter(Turma.id.is_(None))
        .all()
    )
    print("Alunos sem turma:", alunos_sem_turma)