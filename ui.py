import streamlit as st

from pipeline.gemini_intent import extract_intent_gemini
from pipeline.design import generate_design
from pipeline.schema import generate_schema
from pipeline.validator import validate
from pipeline.generator import generate_code
from pipeline.api_generator import generate_api


# =========================
# Sidebar
# =========================

with st.sidebar:

    st.title("AI Compiler")

    st.success("System Ready")

    st.markdown("---")

    st.subheader("Supported Apps")

    st.write("Hospital")
    st.write("Library")
    st.write("Ecommerce")
    st.write("Blog")
    st.write("CRM")
    st.write("School")

    st.markdown("---")

    st.info("Built using Streamlit + Gemini")


# =========================
# Main Page
# =========================

st.markdown("""
# AI Compiler

### AI-Powered Application Generator

Generate:
- Application Design
- Database Schema
- Backend Code
- API Endpoints

using Artificial Intelligence.
""")

st.divider()

prompt = st.text_input(
    "Enter your app idea",
    placeholder="Example: Design a hospital management system"
)


# =========================
# Generate Button
# =========================

generate_btn = st.button(
    "Generate Application",
    use_container_width=True
)

if generate_btn:

    try:

        # =========================
        # Intent Detection
        # =========================

        try:
            intent_type = extract_intent_gemini(prompt)

        except:

            prompt_lower = prompt.lower()

            if "hospital" in prompt_lower:
                intent_type = "Hospital"

            elif "library" in prompt_lower:
                intent_type = "Library"

            elif "ecommerce" in prompt_lower or "shopping" in prompt_lower:
                intent_type = "Ecommerce"

            elif "blog" in prompt_lower:
                intent_type = "Blog"

            elif "crm" in prompt_lower:
                intent_type = "CRM"

            elif "school" in prompt_lower:
                intent_type = "School"

            else:
                intent_type = "Hospital"

            st.warning(
                "Gemini API unavailable. Using local intent detection."
            )

        progress = st.progress(0)

        # Intent
        progress.progress(20)

        intent = {
            "app_type": intent_type.strip(),
            "features": []
        }

        # Design
        design = generate_design(intent)
        progress.progress(40)

        # Schema
        schema = generate_schema(design)
        progress.progress(60)

        # Validation
        errors = validate(design, schema)
        progress.progress(80)

        # Code Generation
        if len(errors) == 0:
            code = generate_code(schema)
            api_code = generate_api(schema)
        else:
            code = "Generation stopped due to validation errors."
            api_code = "API generation stopped due to validation errors."

        progress.progress(100)

        # =========================
        # Tabs
        # =========================

        tab1, tab2, tab3, tab4 = st.tabs(
            ["Intent", "Design", "Schema", "Validation"]
        )

        with tab1:
            st.json(intent)

        with tab2:
            st.json(design)

        with tab3:
            st.json(schema)

        with tab4:
            st.write(errors)

        # =========================
        # Metrics
        # =========================

        st.subheader("Pipeline Status")

        col1, col2, col3 = st.columns(3)

        col1.metric("Entities", len(design["entities"]))
        col2.metric("Tables", len(schema["tables"]))
        col3.metric("APIs", len(schema["tables"]) * 2)

        # =========================
        # Status
        # =========================

        if len(errors) == 0:
            st.success("Validation Passed")
            st.success("Code Generated")
            st.success("API Generated")
        else:
            st.error("Validation Failed")

        # =========================
        # Generated Code
        # =========================

        st.subheader("Generated Code")

        st.code(code, language="python")

        st.download_button(
            label="Download Generated Code",
            data=code,
            file_name="generated_app.py",
            mime="text/plain"
        )

        # =========================
        # Generated API
        # =========================

        st.subheader("Generated API")

        st.code(api_code, language="python")

        st.download_button(
            label="Download Generated API",
            data=api_code,
            file_name="generated_api.py",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Error: {e}")


# =========================
# Footer
# =========================

st.markdown("---")

st.caption(
    "AI Compiler | Internship Task | Built with Python, Streamlit and Gemini AI"
)