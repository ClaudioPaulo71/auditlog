from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

# No BofA você usaria variáveis de ambiente para isso por segurança
DATABASE_URL = "postgresql+asyncpg://user:password@localhost/security_db"

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

# Dependência para o FastAPI injetar a sessão no banco
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session