def generate_code(schema):

    code = ""

    for table_name, fields in schema["tables"].items():

        code += f"class {table_name}:\n"

        for field in fields:
            code += f"    {field} = None\n"

        code += "\n"

    with open("generated_app.py", "w") as file:
        file.write(code)

    return code