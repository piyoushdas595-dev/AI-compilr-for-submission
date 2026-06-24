def generate_design(intent):

    app_type = intent["app_type"].strip()

    print("DESIGN.PY LOADED")
    print("APP TYPE =", app_type)

    design = {
        "entities": [],
        "roles": [],
        "pages": []
    }

    if app_type == "CRM":

        design["entities"] = [
            "User",
            "Contact"
        ]

        design["roles"] = [
            "Admin",
            "User"
        ]

        design["pages"] = [
            "Login",
            "Dashboard",
            "Contacts"
        ]

    elif app_type == "Ecommerce":

        design["entities"] = [
            "User",
            "Product",
            "Order"
        ]

        design["roles"] = [
            "Admin",
            "Customer"
        ]

        design["pages"] = [
            "Login",
            "Products",
            "Cart"
        ]

    elif app_type == "Blog":

        design["entities"] = [
            "User",
            "Post"
        ]

        design["roles"] = [
            "Admin",
            "Author"
        ]

        design["pages"] = [
            "Login",
            "Home",
            "Posts"
        ]

    elif app_type == "Library":

        design["entities"] = [
            "User",
            "Book"
        ]

        design["roles"] = [
            "Admin",
            "Member"
        ]

        design["pages"] = [
            "Login",
            "Books",
            "Dashboard"
        ]

    elif app_type == "Hospital":

        design["entities"] = [
            "Patient",
            "Doctor",
            "Appointment"
        ]

        design["roles"] = [
            "Admin",
            "Doctor",
            "Receptionist"
        ]

        design["pages"] = [
            "Dashboard",
            "Patients",
            "Appointments"
        ]

    elif app_type == "School":

        design["entities"] = [
            "Student",
            "Teacher",
            "Course"
        ]

        design["roles"] = [
            "Admin",
            "Teacher",
            "Student"
        ]

        design["pages"] = [
            "Dashboard",
            "Students",
            "Courses"
        ]

    print("FINAL DESIGN =", design)

    return design