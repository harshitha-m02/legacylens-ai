
import re
from pathlib import Path


def read_cobol_file(file_path: str) -> str:
    """Read COBOL source code."""

    return Path(file_path).read_text(encoding="utf-8")


def extract_program_id(source: str):
    """Extract PROGRAM-ID."""

    pattern = r"PROGRAM-ID\.\s*([A-Z0-9-]+)"

    match = re.search(
        pattern,
        source,
        re.IGNORECASE
    )

    return match.group(1) if match else None


def extract_variables(source: str):
    """Extract COBOL variable declarations."""

    pattern = (
        r"^\s*(\d{2})\s+"
        r"([A-Z0-9-]+)\s+"
        r"PIC\s+([A-Z0-9()V+\-]+)"
    )

    variables = []

    for match in re.finditer(
        pattern,
        source,
        re.IGNORECASE | re.MULTILINE
    ):
        variables.append({
            "level": match.group(1),
            "name": match.group(2),
            "picture": match.group(3)
        })

    return variables


def extract_calls(source: str):
    """Extract external program CALL references."""

    pattern = r"\bCALL\s+['\"]?([A-Z0-9-]+)"

    return re.findall(
        pattern,
        source,
        re.IGNORECASE
    )


def extract_copybooks(source: str):
    """Extract COPY statements."""

    pattern = r"\bCOPY\s+([A-Z0-9-]+)"

    return re.findall(
        pattern,
        source,
        re.IGNORECASE
    )


def analyse_cobol(file_path: str):
    source = read_cobol_file(file_path)

    return {
        "file": Path(file_path).name,
        "program_id": extract_program_id(source),
        "variables": extract_variables(source),
        "calls": extract_calls(source),
        "copybooks": extract_copybooks(source),
        "conditions": extract_conditions(source),
        "arithmetic": extract_arithmetic(source),
        "paragraphs": extract_paragraphs(source),
        "performs": extract_performs(source)
    }


def extract_conditions(source: str):
    """Extract IF conditions with source line numbers."""

    conditions = []

    pattern = r"^\s*IF\s+(.+?)\s*$"

    for match in re.finditer(
        pattern,
        source,
        re.IGNORECASE | re.MULTILINE
    ):
        conditions.append({
            "condition": match.group(1).strip().rstrip("."),
            "line": source.count("\n", 0, match.start()) + 1
        })

    return conditions


def extract_arithmetic(source: str):
    """Extract arithmetic operations."""

    arithmetic = []

    patterns = {
        "SUBTRACT": r"\bSUBTRACT\s+([A-Z0-9-]+)\s+FROM\s+([A-Z0-9-]+)",
        "ADD": r"\bADD\s+([A-Z0-9-]+)\s+TO\s+([A-Z0-9-]+)",
        "MULTIPLY": r"\bMULTIPLY\s+([A-Z0-9-]+)\s+BY\s+([A-Z0-9-]+)",
        "DIVIDE": r"\bDIVIDE\s+([A-Z0-9-]+)\s+INTO\s+([A-Z0-9-]+)"
    }

    for operation, pattern in patterns.items():

        for match in re.finditer(
            pattern,
            source,
            re.IGNORECASE
        ):
            arithmetic.append({
                "operation": operation,
                "operand": match.group(1),
                "target": match.group(2),
                "line": source.count("\n", 0, match.start()) + 1
            })

    return arithmetic

def extract_paragraphs(source: str):
    pattern = r"(?im)^\s{7}([A-Z0-9-]+)\.\s*$"

    return re.findall(pattern, source)

def extract_performs(source: str):
    pattern = r"\bPERFORM\s+([A-Z0-9-]+)"

    return re.findall(pattern, source, re.IGNORECASE)


def extract_paragraphs(source: str):
    """Extract paragraph names from PROCEDURE DIVISION."""

    procedure_match = re.search(
        r"\bPROCEDURE\s+DIVISION\b",
        source,
        re.IGNORECASE
    )

    if not procedure_match:
        return []

    procedure_source = source[procedure_match.end():]

    pattern = (
        r"(?m)^[ \t]{7,}"
        r"([A-Z][A-Z0-9-]*)\.\s*$"
    )

    excluded = {
        "END-IF",
        "END-EVALUATE",
        "END-PERFORM",
        "END-READ",
        "END-WRITE",
        "END-STRING",
        "END-UNSTRING",
        "END-SEARCH",
        "END-COMPUTE",
        "STOP",
        "GOBACK",
        "EXIT"
    }

    paragraphs = re.findall(
        pattern,
        procedure_source,
        re.IGNORECASE
    )

    return [
        name for name in paragraphs
        if name.upper() not in excluded
    ]


def extract_performs(source: str):
    """Extract PERFORM paragraph references."""

    pattern = (
        r"\bPERFORM\s+"
        r"([A-Z][A-Z0-9-]*)"
    )

    return re.findall(
        pattern,
        source,
        re.IGNORECASE
    )


def extract_calls(source: str):
    """Extract external CALL program references."""

    pattern = (
        r"\bCALL\s+"
        r"(?:['\"]([A-Z0-9-]+)['\"]|"
        r"([A-Z0-9-]+))"
    )

    calls = []

    for match in re.finditer(
        pattern,
        source,
        re.IGNORECASE
    ):
        program = match.group(1) or match.group(2)
        calls.append(program)

    return calls




