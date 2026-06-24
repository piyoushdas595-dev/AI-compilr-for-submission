import google.generativeai as genai

# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def extract_intent_gemini(prompt):

    response = model.generate_content(
        f"""
        Classify this application idea.

        App Idea:
        {prompt}

        Return ONLY one word from:

        CRM
        Ecommerce
        Blog
        Library
        Hospital
        School
        Rental
        """
    )

    return response.text.strip()