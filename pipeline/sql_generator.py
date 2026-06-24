def generate_sql(schema):

    sql_code = ""

    for table_name, fields in schema["tables"].items():

        sql_code += f"CREATE TABLE {table_name} (\n"

        for field in fields:
            sql_code += f"    {field} TEXT,\n"

        sql_code += ");\n\n"

    return sql_code