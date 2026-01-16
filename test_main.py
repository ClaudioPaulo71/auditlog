import pytest
from httpx import AsyncClient
from main import app

import pytest
from httpx import AsyncClient, ASGITransport # Adicione ASGITransport
from main import app

@pytest.mark.asyncio
async def test_filter_logs_by_severity():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Criamos um log CRITICAL
        await ac.post("/logs/", json={
            "system_name": "Firewall", "event_type": "ATTACK", 
            "severity": "CRITICAL", "user_id": "admin", 
            "ip_address": "1.1.1.1", "details": "DDoS detected"
        })
        
        # Criamos um log INFO
        await ac.post("/logs/", json={
            "system_name": "UI", "event_type": "NAVIGATE", 
            "severity": "INFO", "user_id": "user1", 
            "ip_address": "1.1.1.2", "details": "User opened dashboard"
        })

        # Testamos o filtro: Buscamos apenas CRITICAL
        response = await ac.get("/logs/?severity=CRITICAL")
    
    logs = response.json()
    assert response.status_code == 200
    assert len(logs) >= 1
    # Verificamos se todos os logs retornados são realmente CRITICAL
    assert all(log["severity"] == "CRITICAL" for log in logs)