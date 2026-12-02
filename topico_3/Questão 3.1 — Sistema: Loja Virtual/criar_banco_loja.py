from sqlalchemy import create_engine
from modelos_loja import Base

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("\nTabelas de loja_virtual.db criadas com sucesso!")


  