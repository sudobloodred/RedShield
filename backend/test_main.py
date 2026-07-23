from fastapi.testclient import TestClient

from ai import AIClient
from main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "project": "GhostLock red Shield",
    }


def test_mock_scan():
    scan_result = {
        "wifi_networks": ["Network 1", "Network 2"],
        "bluetooth_devices": ["Device 1", "Device 2"],
        "permission_findings": {"location": "high"},
    }
    response = client.post("/scan/mock", json=scan_result)
    assert response.status_code == 200
    assert response.json() == scan_result


def test_ai_explain():
    scan_result = {
        "wifi_networks": ["Network 1", "Network 2"],
        "bluetooth_devices": ["Device 1", "Device 2"],
        "permission_findings": {"location": "high"},
    }
    ai_client = AIClient("api_key")
    explanation = ai_client.explain(scan_result)
    assert explanation == {
        "summary": "This is a summary of the scan result",
        "top_risks": ["Risk 1", "Risk 2"],
        "recommended_actions": ["Action 1", "Action 2"],
        "confidence": "high",
    }
