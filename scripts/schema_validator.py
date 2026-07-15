import json
from jsonschema import Draft202012Validator, FormatChecker


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_json_schema(metadata_path, schema_path):
    try:
        metadata = load_json(metadata_path)
        schema = load_json(schema_path)

    except FileNotFoundError as error:
        print(f"ERROR: File not found: {error.filename}")
        return False

    except json.JSONDecodeError as error:
        print(f"ERROR: Invalid JSON: {error}")
        return False

    validator = Draft202012Validator(
        schema,
        format_checker=FormatChecker()
    )

    errors = sorted(
        validator.iter_errors(metadata),
        key=lambda error: list(error.path)
    )

    print("JSON Schema Validation Report")
    print("----------------------------------------")
    print(f"Metadata: {metadata_path}")
    print(f"Schema:   {schema_path}")
    print("----------------------------------------")

    if not errors:
        print("PASS: Metadata conforms to the JSON Schema")
        print("Overall schema status: VALID")
        return True

    for error in errors:
        field_path = ".".join(str(part) for part in error.path)

        if field_path:
            print(f"FAIL: {field_path}: {error.message}")
        else:
            print(f"FAIL: {error.message}")

    print("Overall schema status: INVALID")
    return False


def main():
    validate_json_schema(
        "data/sample_metadata.json",
        "schemas/sample_schema.json"
    )


if __name__ == "__main__":
    main()
