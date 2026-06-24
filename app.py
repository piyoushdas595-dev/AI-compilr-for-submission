from pipeline.intent import extract_intent
from pipeline.design import generate_design
from pipeline.schema import generate_schema
from pipeline.generator import generate_code
from pipeline.validator import validate
from pipeline.api_generator import generate_api

prompt = input("Enter your app idea: ")

# Step 1: Intent
intent = extract_intent(prompt)

if intent["app_type"] == "Unknown":
    print("Unsupported application type.")
    exit()

# Step 2: Design
design = generate_design(intent)

# Step 3: Schema
schema = generate_schema(design)

# Step 4: Validation
errors = validate(design, schema)

# Step 5: Generation
if len(errors) == 0:
    code = generate_code(schema)
    api_code = generate_api(schema)
else:
    code = "Generation stopped due to validation errors."
    api_code = "API generation stopped due to validation errors."

# Output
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

print()

print("GENERATED CODE:")
print(code)

print()

print("GENERATED API:")
print(api_code)