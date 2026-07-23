import pandas as pd
import pytest

from red_shield import RedShield, SecurityModule, fetch_data


def test_red_shield_training_and_prediction():
    red_shield = RedShield()
    training_data = fetch_data()

    results = red_shield.train(training_data, training_data.copy())
    security_predictions, offense_predictions = red_shield.analyze_network_traffic(
        pd.DataFrame({"feature1": [1, 9], "feature2": [10, 2]})
    )

    assert 0 <= results["security"].accuracy <= 1
    assert 0 <= results["offense"].accuracy <= 1
    assert len(security_predictions) == 2
    assert len(offense_predictions) == 2


def test_prediction_requires_training():
    with pytest.raises(RuntimeError, match="must be trained"):
        SecurityModule().predict(
            pd.DataFrame({"feature1": [1], "feature2": [2]})
        )


def test_training_requires_target_column():
    with pytest.raises(ValueError, match="target"):
        SecurityModule().train_model(
            pd.DataFrame({"feature1": [1, 2, 3, 4, 5]})
        )
