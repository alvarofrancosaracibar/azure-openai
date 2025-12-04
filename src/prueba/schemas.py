# schemas.py

import os
import json
from jsonschema import validate, ValidationError

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
SCHEMAS_DIR = os.path.join(BASE_DIR, "schemas")

INPUT_SCHEMA_PATH = os.path.join(SCHEMAS_DIR, "input_schema.json")
OUTPUT_SCHEMA_PATH = os.path.join(SCHEMAS_DIR, "output_schema.json")

with open(INPUT_SCHEMA_PATH, "r") as f:
    INPUT_SCHEMA = json.load(f)

with open(OUTPUT_SCHEMA_PATH, "r") as f:
    OUTPUT_SCHEMA = json.load(f)


def validate_input(data: dict):
    try:
        validate(instance=data, schema=INPUT_SCHEMA)
    except ValidationError as e:
        raise ValueError(f"Invalid input according to schema: {e.message}")


def validate_output(data: dict):
    try:
        validate(instance=data, schema=OUTPUT_SCHEMA)
    except ValidationError as e:
        raise ValueError(f"Invalid output JSON according to schema: {e.message}")
