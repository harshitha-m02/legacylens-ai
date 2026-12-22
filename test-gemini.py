from src.llm.gemini_client import generate_response

from src.llm.gemini_client import analyse_application_with_ai

result = analyse_application_with_ai(
    "sample-data/COBOL",
    "sample-data/JCL"
)

print(result)