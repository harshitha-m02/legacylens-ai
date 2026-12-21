from src.llm.gemini_client import generate_response

prompt = """
You are a senior mainframe modernization engineer.

Explain the following COBOL statement:

IF ACCOUNT-BALANCE > WITHDRAWAL-AMOUNT
    SUBTRACT WITHDRAWAL-AMOUNT FROM ACCOUNT-BALANCE
ELSE
    DISPLAY 'INSUFFICIENT FUNDS'
END-IF

Explain:
1. Business logic
2. Input variables
3. Conditions
4. Possible test scenarios
"""

print(generate_response(prompt))