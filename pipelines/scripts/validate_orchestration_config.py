import json
from pathlib import Path

from pydantic import ValidationError
from validation.schemas.orchestration import OrchestrationConfig


CONFIG_FILE = (
    Path(__file__).resolve().parents[2]
    / "data-lake"
    / "orchestration"
    / "orchestration.json"
)


def main():
    print("Validating the orchestration configuration...")

    with CONFIG_FILE.open(encoding="utf-8") as file:
        config = json.load(file)

    try:
        OrchestrationConfig.model_validate(config)
    except ValidationError as error:
        print("Orchestration configuration is invalid!")
        raise error

    print("Orchestration configuration is valid!")


if __name__ == "__main__":
    main()