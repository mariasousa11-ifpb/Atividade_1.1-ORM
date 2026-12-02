from sqlalchemy import create_engine, func, case, Integer
from sqlalchemy.orm import Session
from modelos_escola import Aluno

engine = create_engine("sqlite:///escola.db", echo=True)
turma_alvo_id = 1

with Session(engine) as session:
    consulta_base = session.query(Aluno).filter(Aluno.turma_id == turma_alvo_id)

    idade_aprox = (
        func.cast(func.strftime("%Y", "now"), Integer)
        - func.cast(func.strftime("%Y", Aluno.data_nascimento), Integer)
    ).label("idade_aproximada")

    status_etario = case(
        (idade_aprox >= 18, "Maior de Idade"),
        else_="Menor de Idade",
    ).label("status")

    consulta_dinamica = consulta_base.add_columns(idade_aprox, status_etario)

    for aluno, idade, status in consulta_dinamica.all():
        print(f"Aluno: {aluno.nome} | Idade Aprox.: {idade} anos | Status: {status}")





