def generate_api(schema):

    api_code = ""

    for table_name in schema["tables"]:

        api_code += f"def create_{table_name.lower()}():\n"
        api_code += "    pass\n\n"

        api_code += f"def get_{table_name.lower()}s():\n"
        api_code += "    pass\n\n"

    return api_code