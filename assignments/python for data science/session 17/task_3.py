import subprocess
import sys
from pathlib import Path


project_dir = Path(__file__).resolve().parent
environment_dir = project_dir / "autofare_env"
subprocess.run([sys.executable, "-m", "venv", str(environment_dir)], check=True)

if sys.platform == "win32":
    environment_python = environment_dir / "Scripts" / "python.exe"
else:
    environment_python = environment_dir / "bin" / "python"

subprocess.run(
    [str(environment_python), "-m", "pip", "install", "requests"],
    check=True,
)

frozen_packages = subprocess.run(
    [str(environment_python), "-m", "pip", "freeze"],
    check=True,
    capture_output=True,
    text=True,
)
(project_dir / "requirements.txt").write_text(frozen_packages.stdout, encoding="utf-8")

installed_packages = subprocess.run(
    [str(environment_python), "-m", "pip", "list"],
    check=True,
    capture_output=True,
    text=True,
)
(project_dir / "pip_list.txt").write_text(installed_packages.stdout, encoding="utf-8")

if sys.platform == "win32":
    print(r"Activate with: .\autofare_env\Scripts\Activate.ps1")
else:
    print("Activate with: source autofare_env/bin/activate")
