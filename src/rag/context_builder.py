def build_hybrid_context(retrieved_chunks, parsed_documents):
    """Combine retrieved COBOL chunks with relevant static analysis data."""

    hybrid_context = []

    for chunk in retrieved_chunks:

        program_id = chunk["program_id"]
        file_name = chunk["file_name"]

        start_line = chunk["start_line"]
        end_line = chunk["end_line"]

        # Find matching parsed COBOL program
        program_data = next(
            (
                data for data in parsed_documents
                if data["program_id"] == program_id
                and data["file"] == file_name
            ),
            None
        )

        if program_data is None:
            continue

        # Filter operations belonging to this paragraph
        def filter_by_line(operations):
            return [
                operation for operation in operations
                if start_line <= operation.get("line", 0) <= end_line
            ]

        context = {
            "file": file_name,
            "program_id": program_id,
            "paragraph": chunk["section"],
            "start_line": start_line,
            "end_line": end_line,
            "source": chunk["content"],
            "similarity_score": chunk["similarity_score"],

            # Program-level information
            "variables": program_data.get("variables", []),

            # Paragraph-level information
            "arithmetic": filter_by_line(
                program_data.get("arithmetic", [])
            ),
            "conditions": filter_by_line(
                program_data.get("conditions", [])
            ),
            "move_operations": filter_by_line(
                program_data.get("move_operations", [])
            ),
            "display_operations": filter_by_line(
                program_data.get("display_operations", [])
            ),

            # Program-level CALL information
            "calls": program_data.get("calls", [])
        }

        hybrid_context.append(context)

    return hybrid_context