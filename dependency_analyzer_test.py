import json

from src.parsers.jcl_parser import analyse_jcl
from src.parsers.cobol_parser import analyse_cobol

from src.analyzers.dependency_analyzer import analyse_dependencies, validate_program_references, analyse_cobol_directory, analyse_jcl_directory

jcl_data = analyse_jcl_directory("sample-data/jcl/withdrawal.jcl")

cobol_data_list = analyse_cobol_directory(
    "sample-data/cobol"
)

relationships = analyse_dependencies(jcl_data, cobol_data_list)

print(json.dumps(relationships, indent=4))

# validation = validate_program_references(
#     jcl_data,
#     cobol_data_list
# )

#print(json.dumps(jcl_data, indent=4))
