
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
    arithmetic = extract_arithmetic(source)
    move_operations = extract_move(source)
    display_operations = extract_display(source)
    if_else_result = extract_if_else(
    source,
    arithmetic,
    move_operations,
    display_operations
)

    return {
        "file": Path(file_path).name,
        "program_id": extract_program_id(source),
        "variables": extract_variables(source),
        "calls": extract_calls(source),
        "copybooks": extract_copybooks(source),
        "conditions": extract_conditions(source),
        "arithmetic": extract_arithmetic(source),
        "paragraphs": extract_paragraphs(source),
        "performs": extract_performs(source),
        "move_operations" : extract_move(source),
        "display_operations" : extract_display(source),
        "if_else_blocks": if_else_result.get("blocks"),
        "errors":if_else_result.get("errors")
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
                "line": source.count("\n", 0, match.start()) + 1, 
                "source": match.group(0)
            })

    arithmetic.sort(key=lambda x: x.get("line", x.get("line", 0)))

    return arithmetic




def extract_paragraphs(source: str):
    """Extract COBOL paragraphs with complete source content."""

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
        r"([A-Z][A-Z0-9-]*)\.[ \t]*$"
    )

    excluded = {
        "END-IF", "END-EVALUATE", "END-PERFORM",
        "END-READ", "END-WRITE", "END-STRING",
        "END-UNSTRING", "END-SEARCH", "END-COMPUTE",
        "STOP", "GOBACK", "EXIT"
    }

    # Keep only valid paragraph declarations
    matches = [
        match for match in re.finditer(
            pattern, procedure_source, re.IGNORECASE
        )
        if match.group(1).upper() not in excluded
    ]

    paragraphs = []

    for index, match in enumerate(matches):

        start_position = match.start()

        if index + 1 < len(matches):
            end_position = matches[index + 1].start()
        else:
            end_position = len(procedure_source)

        paragraph_source = procedure_source[
            start_position:end_position
        ].strip()

        original_start = procedure_match.end() + start_position

        start_line = source.count("\n", 0, original_start) + 1

        end_line = start_line + paragraph_source.count("\n")

        paragraphs.append({
            "name": match.group(1).upper(),
            "line": start_line,
            "end_line": end_line,
            "source": paragraph_source
        })

    return paragraphs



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
        dic = {}
        program = match.group(1) or match.group(2)
        dic["program"] = program
        statement = match.group(0).strip()
        line = source.count("\n", 0, match.start()) + 1
        dic["line"] = line
        dic["source"] = statement
        calls.append(dic)

    calls.sort(key = lambda x: x["line"] )

    return calls

def extract_move(source:str):
    """Move exceution in COBOL"""

    pattern = (
    r'\bMOVE\s+'
    r'("(?:[^"]*)"|\'(?:[^\']*)\'|[A-Z0-9][A-Z0-9.-]*)'
    r'\s+\bTO\s+'
    r'([A-Z0-9-]+)\b'
)

    moves = []

    for match in re.finditer(
        pattern,
                source,
                re.IGNORECASE
    ):
        value = match.group(1)
        target = match.group(2)
        line = source.count("\n", 0, match.start()) + 1
        statement = match.group(0)


        move = {}
        move["operation"] = "MOVE"
        move["value"] = value
        move["target"] = target
        move["line"] = line
        move["source"] = statement

        moves.append(move)

    return moves

def extract_display(source: str):
    """Extract Display statements"""

    variable = []

    pattern = (r'\bDISPLAY\s+(.+?)\s*$')

    for match in re.finditer(
        pattern,
        source,
        re.IGNORECASE|re.MULTILINE
    ):

        display = {}

        value = match.group(1).rstrip(".")
        line = source.count("\n", 0, match.start()) + 1
        statement = match.group(0).strip()

        display["operation"] = "DISPLAY"
        display["value"] = value
        display["line"] = line
        display["source"] = statement

        variable.append(display)

    return variable



def extract_if_else(source: str, arithmetic, move_operations, display_operations):
    stack = []
    res = []
    errors = []

    for line_number, line in enumerate(source.split("\n"), start=1):
        
        line = line.strip()

        if line.startswith("IF "):
            statement = line
            cond = line[2:].strip()
            dic = {}
            dic["condition"] = cond.rstrip('.')
            dic["if_branch"] = []
            dic["else_branch"] = []
            dic["current_branch"] = "if"
            dic["start_line"] = line_number
            dic["if_branch_lines"] = []
            dic["else_branch_lines"] = []
            dic["source"] = statement

            stack.append(dic)
            continue

        if stack:
            if line.startswith("ELSE"):
                stack[-1]["current_branch"] = "else"
                continue


        if line.startswith("END-IF"):


            if stack:

                completed_block = stack.pop()
                completed_block["if_branch"] = enrich_branch(
                                            completed_block["if_branch"],
                                            completed_block["if_branch_lines"],
                                            arithmetic,
                                            move_operations,
                                            display_operations
                                            )

                completed_block["else_branch"] = enrich_branch(
                        completed_block["else_branch"],
                        completed_block["else_branch_lines"],
                        arithmetic,
                        move_operations,
                        display_operations
                    )               
                

                if stack:
                    if stack[-1].get("current_branch") == 'if':
                        completed_block.pop("current_branch")
                        completed_block.pop("if_branch_lines")
                        completed_block.pop("else_branch_lines") 
                        stack[-1]["if_branch"].append(completed_block)
                        continue

                    else:
                        completed_block.pop("current_branch")
                        completed_block.pop("if_branch_lines")
                        completed_block.pop("else_branch_lines") 
                        stack[-1]["else_branch"].append(completed_block)
                        continue

                else:
                    completed_block.pop("current_branch")
                    completed_block.pop("if_branch_lines")
                    completed_block.pop("else_branch_lines")
                    res.append(completed_block)
                    continue

            else:
                dic = {"type": "UNMATCHED_END_IF",
                        "line": line_number,
                        "message": "END-IF has no matching IF"}
                errors.append(dic)

            

        if stack:
            if stack[-1]["current_branch"] == "else":
                stack[-1]["else_branch_lines"].append(line_number)
                continue

            elif stack[-1]["current_branch"] == "if":
                stack[-1]["if_branch_lines"].append(line_number)
                continue

    while stack:
        unclosed_if = stack.pop()
        dic = {"type": "UNCLOSED IF",
               "line": unclosed_if.get("start_line"),
               "message": "IF block has no matching END-IF"}
        errors.append(dic)

    return {
    "blocks": res,
    "errors": errors }


def extract_branch_operations(branch_line_numbers,
    arithmetic,
    move_operations,
    display_operations):

    operations = []
    for i in arithmetic:
        if i["line"] in branch_line_numbers:
            operations.append(i)

    for i in move_operations:
        if i["line"] in branch_line_numbers:
            operations.append(i)

    for i in display_operations:
        if i["line"] in branch_line_numbers:
            operations.append(i)

    operations.sort(key=lambda x: x["line"])

    return operations

def enrich_branch(branch_items, branch_line_numbers,
                  arithmetic, move_operations, display_operations):

    nested_blocks = [
        item for item in branch_items
        if isinstance(item, dict)
    ]

    operations = extract_branch_operations(
        branch_line_numbers,
        arithmetic,
        move_operations,
        display_operations
    )

    return sorted(
        nested_blocks + operations,
        key=lambda x: x.get("start_line", x.get("line", 0))
    )
