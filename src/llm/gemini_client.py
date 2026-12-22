import os

from dotenv import load_dotenv
from google import genai
from src.analyzers.application_analyzer import analyse_application
import json

load_dotenv()


API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

client = genai.Client(api_key=API_KEY)

def build_analysis_prompt(inventory):

    input_data = json.dumps(inventory, indent=4)

    prompt = f"""
    You are a senior mainframe modernization engineer.

    APPLICATION INVENTORY:
    {input_data}

    Analyse the inventory according to the following instructions.

    TASK:
    1. Identify the application and its purpose.
    2. Explain the JCL execution flow.
    3. Explain the COBOL program relationships.
    4. Summarize the business logic.
    5. Identify unresolved dependencies.
    6. Cite source evidence wherever available.

    RULES:
    - Do not invent missing program details.
    - Distinguish extracted facts from inferred explanations.
    - If information is unavailable, explicitly say so.
    - Every technical claim must be supported by the supplied inventory.
    - Include the source filename and line number when available.
    - Do not assume that a CALL relationship means a program executes successfully or that its source is available.

    OUTPUT:
    A structured application analysis.
    """

    return prompt

def generate_response(prompt: str) -> str:
    """Generate a response using Gemini."""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text

def analyse_application_with_ai(cobol_path, jcl_path):

    inventory = analyse_application(cobol_path, jcl_path)
    
    prompt = build_analysis_prompt(inventory)
    
    response = generate_response(prompt)

    return response

