from pathlib import Path
from src.parsers.cobol_parser import analyse_cobol

def load_cobol_files(directory):
    documents = []

    for file_path in Path(directory).glob("*.cbl"):

        file_data = {}
        file_data["file"] = file_path.name
        file_data["language"] = "COBOL"
        file_data["content"] = file_path.read_text(encoding="utf-8")

        documents.append(file_data)

    return documents


def load_cobol_documents(directory):
    parsed_documents = []

    for file_path in Path(directory).glob("*.cbl"):
        cobol_data = analyse_cobol(str(file_path))
        parsed_documents.append(cobol_data)

    return parsed_documents
