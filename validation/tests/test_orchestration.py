import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from validation.schemas.orchestration import OrchestrationConfig


CONFIG_FILE = (
    Path(__file__).resolve().parents[2]
    / "data-lake"
    / "orchestration"
    / "orchestration.json"
)


def test_orchestration_config():
    """Validate the existing ODW orchestration configuration."""

    with CONFIG_FILE.open(encoding="utf-8") as file:
        config = json.load(file)

    try:
        validated = OrchestrationConfig.model_validate(config)

    except ValidationError as error:
        raise AssertionError(
            f"Validation failed for {CONFIG_FILE}:\n{error}"
        ) from error

    assert len(validated.definitions) > 0


def test_orchestration_missing_required_field():
    """Validation should fail when Source_ID is missing."""

    with CONFIG_FILE.open(encoding="utf-8") as file:
        config = json.load(file)

    del config["definitions"][0]["Source_ID"]

    with pytest.raises(ValidationError) as error:
        OrchestrationConfig.model_validate(config)

    assert "Source_ID" in str(error.value)

def test_orchestration_invalid_data_type():
    """Validation should fail when Source_ID is not an integer."""

    with CONFIG_FILE.open(encoding="utf-8") as file:
        config = json.load(file)

    config["definitions"][0]["Source_ID"] = "invalid"

    with pytest.raises(ValidationError) as error:
        OrchestrationConfig.model_validate(config)

    assert "Source_ID" in str(error.value)