from src.parsers.cobol_parser import analyse_cobol


"""{
    "file": "withdrawal.cbl",
    "program_id": "WITHDRAWAL",
    "language": "COBOL",
    "section": "PROCESS-WITHDRAWAL",
    "start_line": 31,
    "end_line": 39,
    "content": "Complete paragraph source..."
}"""

# def chunk_cobol_documents(parsed_documents):

    # documents = []

    # cobol_data = analyse_cobol(parsed_documents)

    # for pragraph in cobol_data["paragraphs"]:

    #     para = {}
    #     para["file_name"] = cobol_data["file"]
    #     para["program_id"] = cobol_data["program_id"]
    #     para["language"] = "COBOL"
    #     para["section"] = pragraph["name"]
    #     para["start_line"] = pragraph["line"]
    #     para["end_line"] = pragraph["end_line"]
    #     para["content"] = pragraph["source"]

    #     documents.append(para)
    # return documents


def chunk_cobol_documents(parsed_documents):
    """Convert parsed COBOL paragraphs into RAG chunks."""

    chunks = []

    for cobol_data in parsed_documents:

        for paragraph in cobol_data.get("paragraphs", []):

            chunk = {
                "file_name": cobol_data["file"],
                "program_id": cobol_data["program_id"],
                "language": "COBOL",
                "section": paragraph["name"],
                "start_line": paragraph["line"],
                "end_line": paragraph["end_line"],
                "content": paragraph["source"]
            }

            chunks.append(chunk)

    return chunks


def chunk_cobol_document(document):
    chunks = []

    # Your implementation

    return chunks