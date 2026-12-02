from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from modelos_escola import Aluno

engine = create_engine("sqlite:///escola.db", echo=True)

with Session(engine) as session:
    aluno = session.get(Aluno, 1)
    if aluno:
        print(f"Aluno encontrado -> Matrícula: {aluno.matricula} | Nome: {aluno.nome}")
    else:
        print("Aluno com ID 1 não encontrado.")

    todos_alunos = session.query(Aluno).all()
    for a in todos_alunos:
        print(a)

    stmt = select(Aluno)

    # Sem .scalars(): retorna lista de objetos Row (tuplas) -> [(<Aluno...>,)]
    resultado_rows = session.execute(stmt).all()
    print("Com .all() (Rows/Tuplas):", resultado_rows)

    # Com .scalars(): retorna lista direta dos objetos Aluno -> [<Aluno...>]
    resultado_objetos = session.execute(stmt).scalars().all()
    print("Com .scalars().all() (Objetos ORM):", resultado_objetos)





