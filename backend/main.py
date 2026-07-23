from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="GhostLock Red Shield")


class ScanResult(BaseModel):
    wifi_networks: list[str]
    bluetooth_devices: list[str]
    permission_findings: dict[str, str]


@app.get("/")
def read_root():
    return {"message": "Welcome to GhostLock red Shield"}


@app.get("/health")
def health():
    return {"status": "ok", "project": "GhostLock red Shield"}


@app.post("/scan/mock", response_model=ScanResult)
async def mock_scan():
    return ScanResult(
        wifi_networks=["Network 1", "Network 2"],
        bluetooth_devices=["Device 1", "Device 2"],
        permission_findings={"location": "high"},
    )
