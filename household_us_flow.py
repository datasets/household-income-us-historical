"""Compatibility entry point; the old positional XLS loader mixed dollar vintages."""
import subprocess
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(root/'scripts/fetch.py')],check=True)
subprocess.run([sys.executable,str(root/'scripts/build.py')],check=True)
