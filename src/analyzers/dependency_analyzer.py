from pathlib import Path

from src.parsers.cobol_parser import analyse_cobol


def extract_jcl_relationships(jcl_jobs):

    relationships = []

    for jcl_data in jcl_jobs:

        job_name = jcl_data.get("job_name")

        for step in jcl_data.get("steps", []):

            step_name = step["step_name"]
            program_name = step["program"]

            # Job contains step
            relationships.append({
                "source": job_name,
                "target": step_name,
                "relationship": "CONTAINS",
                "evidence": {
                    "file": jcl_data["file"],
                    "line": step["line"],
                    "source": step["source"]
    }
            })

            # Step executes program
            relationships.append({
                "source": step_name,
                "target": program_name,
                "relationship": "EXECUTES",
                "evidence": {
                    "file": jcl_data["file"],
                    "line": step["line"],
                    "source": step["source"]
        }
            })

    return relationships

def extract_cobol_relationships(cobol_programs):

    relationships = []

    for cobol_data in cobol_programs:

        program_name = cobol_data.get("program_id")

        for called_program in cobol_data["calls"]:

            relationships.append({
                "source": program_name,
                "target": called_program["program"],
                "relationship": "CALLS",
                "evidence": {
                "file": cobol_data["file"],
                "line": called_program["line"],
                "source": called_program["source"]
    }
            })

    return relationships

def analyse_dependencies(jcl_data, cobol_data):

    relationships = []

    relationships.extend(
        extract_jcl_relationships(jcl_data)
    )

    relationships.extend(
        extract_cobol_relationships(cobol_data)
    )
    return relationships

def validate_program_references(jcl_jobs, cobol_programs):

    known_programs = set()

    for cobol_data in cobol_programs:

        known_programs.add(
            cobol_data.get("program_id")
        )

    referenced_programs = set()

    for jcl_data in jcl_jobs:

        referenced_programs.update( step["program"]
        for step in jcl_data.get("steps", [])
        if step.get("program"))
            

    for data in cobol_programs:
        referenced_programs.update(call["program"]
        for call in cobol_data.get("calls", [])
        if call.get("program"))

    validation = []

    for program in sorted(referenced_programs):
        validation.append({
            "program": program,
            "status": (
                "FOUND" if program in known_programs
                else "UNRESOLVED"
            )
        })

    return validation

def analyse_cobol_directory(directory):

    cobol_programs = []

    for file_path in Path(directory).glob("*.cbl"):

        program_data = analyse_cobol(str(file_path))

        cobol_programs.append(program_data)

    return cobol_programs


def analyse_jcl_directory(directory):

    jcl_jobs = []

    for file_path in Path(directory).glob("*.jcl"):

        program_data = analyse_cobol(str(file_path))

        jcl_jobs.append(program_data)

    return jcl_jobs

