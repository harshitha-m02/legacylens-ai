"""1. Discover and parse JCL files.
2. Discover and parse COBOL files.
3. Collect all jobs and programs.
4. Generate dependency relationships.
5. Validate program references.
6. Return the unified application inventory."""

from pathlib import Path
from src.parsers.cobol_parser import analyse_cobol
from src.parsers.jcl_parser import analyse_jcl
from src.analyzers.dependency_analyzer import analyse_dependencies, validate_program_references

def discover_cobol_programs(cobol_directory):

    cobol_programs = []

    cobol_directory = Path(cobol_directory)

    for path in cobol_directory.glob("*.cbl"):
        
            program_data = analyse_cobol(str(path))
        
            cobol_programs.append(program_data)

    return cobol_programs

def discover_jcl_jobs(jcl_directory):

    jcl_jobs = []

    jcl_directory = Path(jcl_directory)

    for path in jcl_directory.glob("*.jcl"):
             
        program_data = analyse_jcl(str(path))
     
        jcl_jobs.append(program_data)
             
    return jcl_jobs


def analyse_application(cobol_directory, jcl_directory):

    inventory = {}

    jcl_jobs = discover_jcl_jobs(jcl_directory)

    cobol_programs = discover_cobol_programs(cobol_directory)

    relationships = analyse_dependencies(jcl_jobs, cobol_programs)

    validations = validate_program_references(jcl_jobs, cobol_programs)

    if jcl_jobs:
            
            inventory["application"] = jcl_jobs[0]["job_name"]

    inventory["jobs"] = jcl_jobs
    
    inventory["programs"] = cobol_programs

    inventory["summary"] = {"total_programs" : 0, "total_jobs" :0}

    inventory["summary"]["total_programs"] = len(cobol_programs)

    inventory["summary"]["total_jobs"] = len(jcl_jobs)

    inventory["dependencies"] = relationships

    inventory["validation"] = validations

    

    return inventory


    

