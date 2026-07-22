import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class Database:
    def __init__(self, db_file: str | Path):
        self.conn = sqlite3.connect(db_file)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def create_table(self) -> None:
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY,
                timestamp TEXT NOT NULL,
                wifi_networks TEXT NOT NULL,
                bluetooth_devices TEXT NOT NULL,
                permission_findings TEXT NOT NULL
            )
            """
        )
        self.conn.commit()

    def insert_scan(self, scan_result: Any) -> None:
        self.cursor.execute(
            """
            INSERT INTO scans (
                timestamp,
                wifi_networks,
                bluetooth_devices,
                permission_findings
            ) VALUES (?, ?, ?, ?)
            """,
            (
                getattr(
                    scan_result,
                    "timestamp",
                    datetime.now(timezone.utc).isoformat(),
                ),
                json.dumps(self._field(scan_result, "wifi_networks")),
                json.dumps(self._field(scan_result, "bluetooth_devices")),
                json.dumps(self._field(scan_result, "permission_findings")),
            ),
        )
        self.conn.commit()

    @staticmethod
    def _field(scan_result: Any, name: str) -> Any:
        if isinstance(scan_result, dict):
            return scan_result[name]
        return getattr(scan_result, name)

    def get_latest_scan(self) -> dict[str, Any] | None:
        self.cursor.execute("SELECT * FROM scans ORDER BY id DESC LIMIT 1")
        row = self.cursor.fetchone()
        if row is None:
            return None

        result = dict(row)
        for field in (
            "wifi_networks",
            "bluetooth_devices",
            "permission_findings",
        ):
            result[field] = json.loads(result[field])
        return result

    def close(self) -> None:
        self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
