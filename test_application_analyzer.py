from src.analyzers.application_analyzer import analyse_application
from pathlib import Path
import json

cobol_path = Path("sample-data/COBOL")
jcl_path = Path("sample-data/JCL")

data = analyse_application(cobol_path, jcl_path)

print(json.dumps(data, indent=4))