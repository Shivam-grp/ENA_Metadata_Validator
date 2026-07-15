from lxml import etree


def validate_xml(xml_path, xsd_path):
    try:
        xml_document = etree.parse(xml_path)
        xsd_document = etree.parse(xsd_path)

        schema = etree.XMLSchema(xsd_document)

    except OSError as error:
        print(f"ERROR: File problem: {error}")
        return False

    except etree.XMLSyntaxError as error:
        print(f"ERROR: Invalid XML or XSD syntax: {error}")
        return False

    print("XML Schema Validation Report")
    print("----------------------------------------")
    print(f"XML file: {xml_path}")
    print(f"XSD file: {xsd_path}")
    print("----------------------------------------")

    if schema.validate(xml_document):
        print("PASS: XML conforms to the XSD schema")
        print("Overall XML schema status: VALID")
        return True

    print("FAIL: XML does not conform to the XSD schema")

    for error in schema.error_log:
        print(f"FAIL: Line {error.line}: {error.message}")

    print("Overall XML schema status: INVALID")
    return False


def main():
    validate_xml(
        "data/sample_metadata.xml",
        "schemas/sample_schema.xsd"
    )


if __name__ == "__main__":
    main()
