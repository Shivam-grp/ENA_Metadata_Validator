import json
import re
from datetime import datetime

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
    with open(file_path, "r") as file:
        return json.load(file)


def validate_required_fields(metadata):
    is_valid = True

    for field in required_fields:
        if field in metadata and metadata[field] != "":
            print(f"PASS: {field} is present")
        else:
            print(f"FAIL: {field} is missing")
            is_valid = False

    return is_valid


def validate_date(metadata):
    try:
        datetime.strptime(metadata["collection_date"], "%Y-%m-%d")
        print("PASS: collection_date format is valid")
        return True
    except ValueError:
        print("FAIL: collection_date format is invalid. Use YYYY-MM-DD")
        return False


def validate_platform(metadata):
    if metadata["sequencing_platform"] in allowed_platforms:
        print("PASS: sequencing_platform is valid")
        return True
    else:
        print("FAIL: sequencing_platform is not recognised")
        return False


def validate_organism(metadata):
    if metadata["organism"] in allowed_organisms:
        print("PASS: organism is recognised")
        return True
    else:
        print("FAIL: organism is not recognised")
        return False


def validate_country(metadata):
    if metadata["country"] in allowed_countries:
        print("PASS: country is recognised")
        return True
    else:
        print("FAIL: country is not recognised")
        return False


def validate_sample_name(metadata):
    sample_name = metadata["sample_name"]

    if re.match(r"^Sample[0-9]{3}$", sample_name):
        print("PASS: sample_name format is valid")
        return True
    else:
        print("FAIL: sample_name must look like Sample001")
        return False


def save_report(report_lines):
    with open("reports/validation_report.txt", "w") as file:
        for line in report_lines:
            file.write(line + "\n")


metadata = load_metadata("data/sample_metadata.json")

report = []

report.append("ENA Metadata Validation Report")
report.append("--------------------------------")

print("ENA Metadata Validation Report")
print("--------------------------------")

fields_valid = validate_required_fields(metadata)
date_valid = validate_date(metadata)
platform_valid = validate_platform(metadata)
organism_valid = validate_organism(metadata)
country_valid = validate_country(metadata)
sample_name_valid = validate_sample_name(metadata)

print("--------------------------------")

if fields_valid and date_valid and platform_valid and organism_valid and country_valid and sample_name_valid:
    print("Overall status: VALID")
else:
    print("Overall status: INVALID")

report.append("--------------------------------")

if (
    fields_valid
    and date_valid
    and platform_valid
    and organism_valid
    and country_valid
    and sample_name_valid
):
    report.append("Overall status: VALID")
else:
    report.append("Overall status: INVALID")

save_report(report)
