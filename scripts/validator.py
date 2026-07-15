import json
import re
from datetime import datetime
from pathlib import Path


required_fields = [
    "sample_name",
    "organism",
    "sequencing_platform",
    "collection_date",
    "country"
]

allowed_platforms = [
    "Oxford Nanopore",
    "Illumina",
    "PacBio"
]

allowed_organisms = [
    "Campylobacter jejuni",
    "Escherichia coli",
    "Salmonella enterica"
]

allowed_countries = [
    "United Kingdom",
    "Canada",
    "Germany",
    "India",
    "France",
    "United States"
]


def load_metadata(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def add_result(results, passed, message):
    if passed:
        results.append(f"PASS: {message}")
    else:
        results.append(f"FAIL: {message}")

    return passed


def validate_required_fields(metadata, results):
    is_valid = True

    for field in required_fields:
        value = metadata.get(field)

        if isinstance(value, str) and value.strip():
            add_result(results, True, f"{field} is present")
        else:
            add_result(results, False, f"{field} is missing or empty")
            is_valid = False

    return is_valid


def validate_date(metadata, results):
    date_text = metadata.get("collection_date", "")

    try:
        collection_date = datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        return add_result(
            results,
            False,
            "collection_date is invalid; use YYYY-MM-DD"
        )

    if collection_date > datetime.today():
        return add_result(
            results,
            False,
            "collection_date cannot be in the future"
        )

    if collection_date.year < 1900:
        return add_result(
            results,
            False,
            "collection_date is unrealistically old"
        )

    return add_result(results, True, "collection_date is valid")


def validate_platform(metadata, results):
    platform = metadata.get("sequencing_platform", "")

    if platform in allowed_platforms:
        return add_result(
            results,
            True,
            "sequencing_platform is recognised"
        )

    return add_result(
        results,
        False,
        "sequencing_platform is not recognised"
    )


def validate_organism(metadata, results):
    organism = metadata.get("organism", "")

    if organism in allowed_organisms:
        return add_result(results, True, "organism is recognised")

    return add_result(results, False, "organism is not recognised")


def validate_country(metadata, results):
    country = metadata.get("country", "")

    if country in allowed_countries:
        return add_result(results, True, "country is recognised")

    return add_result(results, False, "country is not recognised")


def validate_sample_name(metadata, results):
    sample_name = metadata.get("sample_name", "")

    if re.fullmatch(r"Sample[0-9]{3}", sample_name):
        return add_result(results, True, "sample_name format is valid")

    return add_result(
        results,
        False,
        "sample_name must follow the pattern Sample001"
    )


def create_report(input_file, results, overall_valid):
    report_directory = Path("reports")
    report_directory.mkdir(exist_ok=True)

    report_path = report_directory / "validation_report.txt"

    passed_count = sum(
        result.startswith("PASS:")
        for result in results
    )

    failed_count = sum(
        result.startswith("FAIL:")
        for result in results
    )

    report_lines = [
        "ENA Metadata Validation Report",
        "=" * 40,
        f"Input file: {input_file}",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "-" * 40,
        *results,
        "-" * 40,
        f"Passed checks: {passed_count}",
        f"Failed checks: {failed_count}",
        f"Overall status: {'VALID' if overall_valid else 'INVALID'}"
    ]

    report_text = "\n".join(report_lines)

    print(report_text)

    with open(report_path, "w", encoding="utf-8") as report_file:
        report_file.write(report_text + "\n")

    print(f"\nReport saved to: {report_path}")


def main():
    input_file = "data/sample_metadata.json"
    results = []

    try:
        metadata = load_metadata(input_file)

    except FileNotFoundError:
        print(f"ERROR: File not found: {input_file}")
        return

    except json.JSONDecodeError as error:
        print(f"ERROR: Invalid JSON: {error}")
        return

    checks = [
        validate_required_fields(metadata, results),
        validate_date(metadata, results),
        validate_platform(metadata, results),
        validate_organism(metadata, results),
        validate_country(metadata, results),
        validate_sample_name(metadata, results)
    ]

    overall_valid = all(checks)

    create_report(
        input_file,
        results,
        overall_valid
    )


if __name__ == "__main__":
    main()
