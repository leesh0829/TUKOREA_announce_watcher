import subprocess
import sys
import tomllib
from pathlib import Path
metadata = tomllib.loads((Path(__file__).resolve().parent.parent / "pyproject.toml").read_text(encoding="utf-8-sig"))
subprocess.run([sys.executable, "-m", "pip", "install", *metadata["project"]["dependencies"]], check=True)
