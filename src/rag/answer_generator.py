
from src.llm.gemini_client import generate_response
from src.rag.context_builder import build_hybrid_context


def build_answer_prompt(query, hybrid_context):
    """Build a source-grounded prompt using retrieved COBOL context."""

    context = ""

    for index, chunk in enumerate(hybrid_context, start=1):

        context += f"""
        SOURCE {index}

        File: {chunk['file']}
        Program: {chunk['program_id']}
        Paragraph: {chunk['paragraph']}
        Start Line: {chunk['start_line']}
        End Line: {chunk['end_line']}

        #static analysis data
        variable: {chunk.get("variables")}
        calls: {chunk.get("calls")}
        arithmetic: {chunk.get("arithmetic")}
        conditions: {chunk.get("conditions")}
        move_operations: {chunk.get("move_operations")}
        display_operations : {chunk.get("display_operations")}

        COBOL SOURCE:
        {chunk['source']}

        Similarity Score: {chunk['similarity_score']}
        """

    

    prompt = f"""
    You are LegacyLens AI, an expert mainframe modernization assistant.

    Your task is to explain legacy COBOL application behaviour
    using only the supplied source code.

    USER QUESTION:
    {query}

    RETRIEVED SOURCE CONTEXT:
    {context}

    INSTRUCTIONS:

    1. Answer the user's question using the retrieved source code.
    2. Explain the relevant COBOL business logic in plain English.
    3. Explain IF/ELSE conditions and their outcomes where relevant.
    4. Cite the filename, program ID, paragraph name and line range.
    5. Distinguish directly observed source behaviour from assumptions.
    6. Do not invent variables, statements, dependencies or behaviour.
    7. If the supplied context is insufficient, explicitly mention
       what information is missing.
    8. Do not treat similarity scores as proof of correctness.
    9. Do not assume that a program or CALL executes successfully
       merely because it appears in the source.

    RESPONSE FORMAT:

    1. Summary
    2. Business Logic Explanation
    3. Source Evidence
    4. Assumptions or Missing Information

    """

    return prompt


def generate_answer(query, hybrid_context):
    """Generate an explanation from retrieved COBOL source."""

    if not hybrid_context:
        return "No relevant COBOL source code was found."

    prompt = build_answer_prompt(query, hybrid_context)

    answer = generate_response(prompt)

    return answer

