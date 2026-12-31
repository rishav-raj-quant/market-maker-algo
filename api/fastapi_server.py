from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

app = FastAPI(
    title="HFT Management API",
    description="Local API example exposing simulated engine status and settings.",
    version="2.0.0"
)

# Shared memory/state for the trading engine
engine_state = {
    "status": "RUNNING",
    "inventory": {"BTC": 1.5, "USD": 50000.0},
    "realized_pnl": 1250.50,
    "uptime_seconds": 0,
    "risk_limits": {"max_position": 0.0, "max_drawdown": 0.0}
}
start_time = time.time()

class RiskLimitUpdate(BaseModel):
    max_position: float
    max_drawdown: float

@app.get("/api/v1/status")
async def get_status():
    """Returns the local example state; it is not connected to a live venue."""
    engine_state["uptime_seconds"] = int(time.time() - start_time)
    return engine_state

@app.post("/api/v1/risk")
async def update_risk_limits(limits: RiskLimitUpdate):
    """Store example risk-limit values in API state; no matching-engine control is wired."""
    if limits.max_drawdown <= 0:
        raise HTTPException(status_code=400, detail="Drawdown must be positive.")
    engine_state["risk_limits"] = limits.dict()\n    return {"message": "Example API state updated; matching engine is not connected.", "new_limits": limits.dict()}

@app.post("/api/v1/kill-switch")
async def emergency_kill():
    """Set the local example status to HALTED; no live orders are connected."""
    engine_state["status"] = "HALTED"
    return {"message": "Local example status set to HALTED. No exchange orders were cancelled."}
