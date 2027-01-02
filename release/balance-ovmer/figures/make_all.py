"""Draw all figures from results/ into figures/pdf/. $RESULTS and $FIGURES override the two folders."""

import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    for script in sorted(Path(__file__).parent.glob("fig*.py"), key=lambda p: int(p.stem[3:].split("_")[0])):
        subprocess.run([sys.executable, str(script)], check=True)
