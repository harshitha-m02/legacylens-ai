
import json

from src.parsers.jcl_parser import analyse_jcl


result = analyse_jcl(
    "sample-data/JCL/withdrawal.jcl"
)

print(json.dumps(result, indent=4))
