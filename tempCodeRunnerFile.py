from pipeline.intent import extract_intent
from pipeline.design import generate_design
from pipeline.schema import generate_schema
from pipeline.validator import validate

prompt = input("Enter your app idea: ")

intent = extract_intent(prompt)

design = generate_design(intent)
schema = generate_schema(design)
errors = validate(design, schema)

print("INTENT:")
print(intent)

print()

print("DESIGN:")
print(design)

print()

print("SCHEMA:")
print(schema)
print()

print("VALIDATION:")
print(errors)