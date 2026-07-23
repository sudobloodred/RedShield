from typing import Any


class AIClient:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def explain(self, scan_result: Any) -> dict[str, Any]:
        return {
            "summary": "This is a summary of the scan result",
            "top_risks": ["Risk 1", "Risk 2"],
            "recommended_actions": ["Action 1", "Action 2"],
            "confidence": "high",
        }
