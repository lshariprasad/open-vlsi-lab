"""Check external action and reusable workflow references in GitHub workflows."""
from pathlib import Path
import re

import yaml


def pinned(ref):
    if not isinstance(ref, str):
        return False
    if ref.startswith("./"):
        return True
    if ref.startswith("docker://"):
        return bool(re.fullmatch(r"docker://[^@\s]+@sha256:[0-9a-f]{64}", ref))
    return bool(re.fullmatch(r"[^@\s]+/[^@\s]+@[0-9a-fA-F]{40}", ref))


def references(document):
    for job_id, job in document["jobs"].items():
        if "uses" in job:
            yield job_id, job["uses"]
        for index, step in enumerate(job.get("steps", []), 1):
            if "uses" in step:
                yield f"{job_id} step {index}", step["uses"]


def main():
    errors = count = 0
    for path in sorted(Path(".github/workflows").iterdir()):
        if path.suffix not in (".yml", ".yaml"):
            continue
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        for location, ref in references(doc):
            count += 1
            if not pinned(ref):
                print(f"{path}: {location} requires an immutable reference")
                errors += 1
    print(f"Checked {count} references, {errors} violations")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
