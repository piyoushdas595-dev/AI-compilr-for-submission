def validate(design, schema):

    errors = []

    for entity in design["entities"]:

        if entity not in schema["tables"]:
            errors.append(
                f"Missing table for entity: {entity}"
            )

    return errors