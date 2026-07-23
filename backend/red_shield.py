from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


TARGET_COLUMN = "target"


@dataclass(frozen=True)
class TrainingResult:
    accuracy: float
    training_samples: int
    test_samples: int


class ThreatClassifier:
    """Shared classifier behavior for the security and offense modules."""

    def __init__(self) -> None:
        self.model: Pipeline | None = None
        self.feature_names: list[str] = []

    def train_model(self, data: pd.DataFrame) -> TrainingResult:
        self._validate_training_data(data)

        features = data.drop(columns=TARGET_COLUMN)
        target = data[TARGET_COLUMN]
        self.feature_names = list(features.columns)

        stratify = target if target.value_counts().min() >= 2 else None
        x_train, x_test, y_train, y_test = train_test_split(
            features,
            target,
            test_size=0.2,
            random_state=42,
            stratify=stratify,
        )
        pipeline = Pipeline(
            [
                ("scaler", StandardScaler()),
                (
                    "random_forest",
                    RandomForestClassifier(n_estimators=100, random_state=42),
                ),
            ]
        )
        pipeline.fit(x_train, y_train)
        self.model = pipeline

        predictions = pipeline.predict(x_test)
        return TrainingResult(
            accuracy=float(accuracy_score(y_test, predictions)),
            training_samples=len(x_train),
            test_samples=len(x_test),
        )

    def predict(self, data: pd.DataFrame) -> Any:
        if self.model is None:
            raise RuntimeError("The model must be trained before prediction.")

        missing = set(self.feature_names) - set(data.columns)
        if missing:
            missing_names = ", ".join(sorted(missing))
            raise ValueError(f"Prediction data is missing features: {missing_names}")

        return self.model.predict(data[self.feature_names])

    @staticmethod
    def _validate_training_data(data: pd.DataFrame) -> None:
        if TARGET_COLUMN not in data.columns:
            raise ValueError(f"Training data must contain a '{TARGET_COLUMN}' column.")
        if len(data) < 5:
            raise ValueError("Training data must contain at least five rows.")
        if data[TARGET_COLUMN].nunique() < 2:
            raise ValueError("Training data must contain at least two target classes.")
        if data.drop(columns=TARGET_COLUMN).empty:
            raise ValueError("Training data must contain at least one feature.")


class SecurityModule(ThreatClassifier):
    pass


class OffenseModule(ThreatClassifier):
    pass


class DecisionEngine:
    def __init__(self) -> None:
        self.security_module = SecurityModule()
        self.offense_module = OffenseModule()

    def train_model(
        self,
        security_data: pd.DataFrame,
        offense_data: pd.DataFrame,
    ) -> dict[str, TrainingResult]:
        return {
            "security": self.security_module.train_model(security_data),
            "offense": self.offense_module.train_model(offense_data),
        }

    def predict(self, data: pd.DataFrame) -> tuple[Any, Any]:
        security_prediction = self.security_module.predict(data)
        offense_prediction = self.offense_module.predict(data)
        return security_prediction, offense_prediction


def fetch_data() -> pd.DataFrame:
    """Return deterministic sample data until external threat feeds are connected."""
    return pd.DataFrame(
        {
            "feature1": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            "feature2": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
            TARGET_COLUMN: [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
        }
    )


class RedShield:
    def __init__(self) -> None:
        self.decision_engine = DecisionEngine()

    def collect_threat_intelligence(self) -> pd.DataFrame:
        return fetch_data()

    def train(
        self,
        security_data: pd.DataFrame,
        offense_data: pd.DataFrame,
    ) -> dict[str, TrainingResult]:
        return self.decision_engine.train_model(security_data, offense_data)

    def analyze_network_traffic(self, data: pd.DataFrame) -> tuple[Any, Any]:
        return self.decision_engine.predict(data)


if __name__ == "__main__":
    red_shield = RedShield()
    threat_intelligence_data = red_shield.collect_threat_intelligence()
    results = red_shield.train(
        threat_intelligence_data,
        threat_intelligence_data.copy(),
    )
    network_traffic_data = pd.DataFrame(
        {
            "feature1": [1, 5, 9],
            "feature2": [10, 6, 2],
        }
    )
    security_predictions, offense_predictions = (
        red_shield.analyze_network_traffic(network_traffic_data)
    )
    print("Training results:", results)
    print("Security predictions:", security_predictions.tolist())
    print("Offense predictions:", offense_predictions.tolist())
