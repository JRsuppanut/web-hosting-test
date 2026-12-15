from lxml import etree

# Load XSD schema and XML file
schema_doc = etree.parse("schema.xsd")
schema = etree.XMLSchema(schema_doc)
xml_doc = etree.parse("info.xml")

# Validate XML against the XSD schema
if schema.validate(xml_doc):
    print("info.xml is valid against schema.xsd")
else:
    print("Validation failed:")
    print(schema.error_log)
