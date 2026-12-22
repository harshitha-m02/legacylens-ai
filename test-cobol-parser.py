
import json

from src.parsers.cobol_parser import analyse_cobol


result = analyse_cobol(
    "sample-data/cobol/withdrawal.cbl"
)

print(json.dumps(result, indent=4))
