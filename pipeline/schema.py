def generate_schema(design):

    schema = {
        "tables": {}
    }

    if "User" in design["entities"]:
        schema["tables"]["User"] = [
            "id",
            "name",
            "email"
        ]

    if "Product" in design["entities"]:
        schema["tables"]["Product"] = [
            "id",
            "title",
            "price"
        ]

    if "Order" in design["entities"]:
        schema["tables"]["Order"] = [
            "id",
            "user_id"
        ]

    if "Post" in design["entities"]:
        schema["tables"]["Post"] = [
            "post_id",
            "post_title",
            "content",
            "user_id"
        ]

    if "Book" in design["entities"]:
        schema["tables"]["Book"] = [
            "book_id",
            "title",
            "author"
        ]

    if "Patient" in design["entities"]:
        schema["tables"]["Patient"] = [
            "patient_id",
            "name",
            "age"
        ]

    if "Doctor" in design["entities"]:
        schema["tables"]["Doctor"] = [
            "doctor_id",
            "name",
            "specialization"
        ]

    if "Appointment" in design["entities"]:
        schema["tables"]["Appointment"] = [
            "appointment_id",
            "patient_id",
            "doctor_id"
        ]

    if "Student" in design["entities"]:
        schema["tables"]["Student"] = [
            "student_id",
            "name",
            "email"
        ]

    if "Teacher" in design["entities"]:
        schema["tables"]["Teacher"] = [
            "teacher_id",
            "name",
            "subject"
        ]

    if "Course" in design["entities"]:
        schema["tables"]["Course"] = [
            "course_id",
            "course_name",
            "teacher_id"
        ]

    return schema