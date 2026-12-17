"""Run and check every included project using its own public command line."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for project in sorted((root / "projects").iterdir()):
    if (project / "main.py").is_file():
        print(f"\n=== {project.name} ===", flush=True)
        subprocess.run([sys.executable, "main.py"], cwd=project, check=True)
        subprocess.run([sys.executable, "verify_sample.py"], cwd=project, check=True)
