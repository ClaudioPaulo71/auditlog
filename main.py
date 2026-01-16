from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

app = FastAPI(title="BofA Security Audit API")

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import models, schemas, database

app = FastAPI(title="BofA Security Audit API")

# Rota para criar um log de auditoria
@app.post("/logs/", response_model=schemas.AuditLogResponse, status_code=201)
async def create_security_log(log: schemas.AuditLogCreate, db: AsyncSession = Depends(database.get_db)):
    # Criamos a instância do Model baseada no Schema recebido
    new_log = models.AuditLog(**log.model_dump())
    
    db.add(new_log)
    await db.commit()
    await db.refresh(new_log)
    
    return new_log

# Rota para listar logs (Simulação de monitoramento)
@app.get("/logs/", response_model=list[schemas.AuditLogResponse])
async def get_logs(
    severity: Optional[str] = None, 
    db: AsyncSession = Depends(database.get_db)
):
    query = select(models.AuditLog)
    if severity:
        # Filtro essencial para analistas de segurança
        query = query.where(models.AuditLog.severity == severity.upper())
    
    result = await db.execute(query)
    return result.scalars().all()