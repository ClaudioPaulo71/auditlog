from sqlalchemy import Column, Integer, String, DateTime, Text, TIMESTAMP
from database import Base
from datetime import datetime, timezone # Use o timezone nativo


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(TIMESTAMP(timezone=True), default=lambda: datetime.now(timezone.utc))
    system_name = Column(String(50))
    event_type = Column(String(50)) # LOGIN, ACCESS, UPDATE
    severity = Column(String(20))   # CRITICAL, WARNING, INFO
    user_id = Column(String(100))
    ip_address = Column(String(45))
    details = Column(Text)