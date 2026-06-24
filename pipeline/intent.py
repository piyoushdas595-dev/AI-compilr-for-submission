def extract_intent(prompt):

    features = []

    if "login" in prompt.lower():
        features.append("login")

    if "contacts" in prompt.lower():
        features.append("contacts")

    if "dashboard" in prompt.lower():
        features.append("dashboard")

    app_type = "Unknown"

    crm_keywords = [
        "crm",
        "customer relationship management"
    ]

    ecommerce_keywords = [
        "ecommerce",
        "e-commerce",
        "online store"
    ]

    blog_keywords = [
        "blog",
        "content management"
    ]

    for word in crm_keywords:
        if word in prompt.lower():
            app_type = "CRM"

    for word in ecommerce_keywords:
        if word in prompt.lower():
            app_type = "Ecommerce"

    for word in blog_keywords:
        if word in prompt.lower():
            app_type = "Blog"

    library_keywords = [
        "library",
        "book management"
    ]

    for word in library_keywords:
        if word in prompt.lower():
            app_type = "Library"

    intent = {
        "app_type": app_type,
        "features": features
    }

    return intent