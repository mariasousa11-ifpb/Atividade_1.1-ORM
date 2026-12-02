from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///loja_virtual.db", echo=True)

with engine.connect() as conn:
    resultado = conn.execute(text("SELECT 'Sistema de Loja Virtual Conectado com Sucesso!'"))
    mensagem = resultado.scalar()
    print(f"\nResultado: {mensagem}")







