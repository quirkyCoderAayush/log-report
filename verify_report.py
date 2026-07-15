from pathlib import Path
import subprocess
import sys

repo = Path(__file__).resolve().parent
subprocess.run([sys.executable, str(repo / 'solution' / 'solve.py')], check=True)
print(Path('/app/report.json').read_text())
