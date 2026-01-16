from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

# O que a API espera receber (POST)
class AuditLogCreate(BaseModel):
    system_name: str
    event_type: str
    severity: str
    user_id: str
    ip_address: str
    details: str

# O que a API devolve (Response) - Inclui ID e Timestamp
class AuditLogResponse(AuditLogCreate):
    id: int
    timestamp: datetime
    
    model_config = ConfigDict(from_attributes=True) # Permite ler do SQLAlchemy