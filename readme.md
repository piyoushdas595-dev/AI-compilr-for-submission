# AI Compiler

## Overview

AI Compiler is a Python-based application that generates the basic structure of a software application from a simple text description. The project was developed as part of an internship assignment to explore how Artificial Intelligence can assist in software design and code generation.

The system accepts an application idea such as:

* Hospital Management System
* Library Management System
* E-commerce Platform
* School Management System

and automatically generates:

* Application Design
* Database Schema
* Validation Reports
* Backend Code Templates
* API Templates

## How It Works

The project follows a pipeline-based architecture:

1. User enters an application idea through the Streamlit interface.
2. The Intent Detection module identifies the application type.
3. The Design Generator creates entities and relationships.
4. The Schema Generator produces database tables.
5. The Validator checks for consistency and errors.
6. The Code Generator creates backend code templates.
7. The API Generator creates API endpoint templates.

If the Gemini API is unavailable or quota is exhausted, the system automatically falls back to local intent detection to ensure uninterrupted functionality.

## Project Structure

pipeline/

* gemini_intent.py
* design.py
* schema.py
* validator.py
* generator.py
* api_generator.py
* sql_generator.py

Main Files:

* ui.py
* app.py
* generated_app.py

## Technologies Used

* Python
* Streamlit
* Gemini AI API
* JSON
* Git & GitHub

## Features

* AI-based intent classification
* Automated application design generation
* Database schema generation
* Validation pipeline
* Backend code generation
* API generation
* Download generated files
* Streamlit web interface

## Challenges Faced

During development, challenges included:

* Gemini API quota limitations
* API model compatibility issues
* GitHub secret scanning restrictions
* Pipeline integration and debugging

These issues were resolved through fallback logic, code refactoring, and secure key management practices.

## Future Improvements

* Authentication system
* More application categories
* Cloud deployment
* Advanced code generation
* Frontend generation support



Piyoush Das

B.Tech Computer Science Engineering
