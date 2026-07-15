# ENA Metadata Validation and Helpdesk Toolkit

An educational, ENA-inspired prototype for validating biological sample metadata and supporting users with common metadata-submission questions.

> This project is not an official European Nucleotide Archive submission service and is not affiliated with EMBL-EBI.

## Project purpose

The toolkit demonstrates a user-support workflow for biological metadata:

1. Read sample metadata from JSON.
2. Validate required fields and controlled values with Python.
3. Validate JSON structure using JSON Schema.
4. Validate XML metadata using an XSD schema.
5. Store sample records in a relational SQLite database.
6. Explore stored metadata through a Streamlit dashboard.
7. Explain common validation problems through a grounded helpdesk assistant.

## Features

- Python metadata validation
- Required-field checking
- Collection-date validation
- Sample-name pattern validation
- Controlled sequencing-platform values
- Controlled organism and country demonstration vocabularies
- JSON Schema validation
- XML and XSD validation
- Human-readable validation reports
- SQLite database integration
- SQL table creation, insertion and querying
- Streamlit metadata dashboard
- Grounded helpdesk assistant
- Confidence labels and human-escalation response

## Technologies

- Python
- Linux / UNIX command line
- JSON
- JSON Schema
- XML
- XSD
- SQLite
- SQL
- Streamlit
- pandas
- lxml
- Git and GitHub

## Project structure

```text
ENA_Metadata_Validator/
├── data/
│   ├── sample_metadata.json
│   └── sample_metadata.xml
├── database/
│   ├── ena.db
│   └── schema.sql
├── docs/
│   └── helpdesk_faq.json
├── reports/
│   └── validation_report.txt
├── schemas/
│   ├── sample_schema.json
│   └── sample_schema.xsd
├── scripts/
│   ├── validator.py
│   ├── schema_validator.py
│   ├── xml_validator.py
│   └── database_manager.py
├── chatbot.py
├── dashboard.py
├── requirements.txt
├── .gitignore
└── README.md 
