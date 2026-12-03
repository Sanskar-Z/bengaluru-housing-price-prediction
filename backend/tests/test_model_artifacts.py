import json
import math

from app.config import settings
from app.core.model_loader import load_catboost_model
from app.schemas.prediction import PredictionInput
from app.services.model_service import ModelService


def test_model_file_loads():
    assert settings.MODEL_PATH.is_file()
    model = load_catboost_model(settings.MODEL_PATH)
    assert model is not None
    assert len(model.feature_names_) > 0


def test_metadata_json_contains_metrics():
    assert settings.METADATA_PATH.is_file()
    metadata = json.loads(settings.METADATA_PATH.read_text(encoding="utf-8"))

    assert isinstance(metadata, dict)
    assert isinstance(metadata.get("features"), list)
    assert len(metadata["features"]) > 0

    metrics = metadata.get("test_metrics")
    assert isinstance(metrics, dict)
    for key in ("r2", "rmse", "mae"):
        assert key in metrics
        assert isinstance(metrics[key], (int, float))
        assert math.isfinite(metrics[key])


def test_sample_prediction_is_positive_finite():
    service = ModelService()
    service.load()

    sample = PredictionInput(
        area_type="Super built-up Area",
        availability="Ready To Move",
        location="Whitefield",
        bath=2,
        balcony=1,
        bhk_num=2,
        total_sqft_cleaned=1200,
    )

    predicted_price = service.predict(sample)
    assert isinstance(predicted_price, float)
    assert math.isfinite(predicted_price)
    assert predicted_price > 0
