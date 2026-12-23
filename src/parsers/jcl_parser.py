
import re
from pathlib import Path


def read_jcl_file(file_path: str) -> str:
    """Read JCL source file."""

    return Path(file_path).read_text(
        encoding="utf-8"
    )


def extract_job_name(source: str):
    """Extract JOB name."""

    pattern = r"(?im)^//([A-Z0-9@$#]+)\s+JOB\b"

    match = re.search(pattern, source)

    return match.group(1) if match else None


def extract_job_steps(source: str):
    """Extract EXEC PGM statements."""

    pattern = (
    r"(?im)^//([A-Z0-9@$#]+)\s+"
    r"EXEC\s+PGM\s*=\s*([A-Z0-9@$#-]+)"
)

    steps = []

    for match in re.finditer(pattern, source):
        steps.append({
            "step_name": match.group(1),
            "program": match.group(2),
            "line": source.count("\n", 0, match.start()) + 1,
            "source": match.group(0)
        })

    return steps


def extract_datasets(source: str):
    """Extract DD statement dataset references."""

    pattern = (
        r"(?im)^//([A-Z0-9@$#]+)\s+DD\b"
        r"(?:(?!\n//).)*?"
        r"\bDSN\s*=\s*([A-Z0-9@#$().]+)"
    )

    datasets = []

    for match in re.finditer(pattern, source):
        datasets.append({
            "dd_name": match.group(1),
            "dataset": match.group(2),
            "line": source.count(
                "\n", 0, match.start()
            ) + 1,
            "source": match.group(0)
        })

    return datasets


def analyse_jcl(file_path: str):
    """Run static analysis on a JCL file."""

    source = read_jcl_file(file_path)
    jcl_data = []

    return {
        "file": Path(file_path).name,
        "job_name": extract_job_name(source),
        "steps": extract_job_steps(source),
        "datasets": extract_datasets(source)
    }
