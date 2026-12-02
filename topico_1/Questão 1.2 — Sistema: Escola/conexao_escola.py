from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///:memory:", echo=True)

with engine.connect() as conn:
    versao = conn.execute(text("SELECT sqlite_version()")).scalar()
    print(f"\nVersão do SQLite em uso: {versao}")