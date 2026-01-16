import asyncio
from database import engine, Base
import models # Garante que os modelos sejam carregados

async def create_tables():
    async with engine.begin() as conn:
        # Isso cria as tabelas baseadas nos seus modelos
        await conn.run_sync(Base.metadata.create_all)
    print("Tabels created successfully!")

if __name__ == "__main__":
    asyncio.run(create_tables())