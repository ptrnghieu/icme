"""Figure 6: computation of EW-F (TikZ, needs pdflatex)."""

import shutil
import subprocess
import tempfile
from pathlib import Path

from style import OUT


def main():
    source = Path(__file__).with_name("fig6_wheel.tex")
    if not shutil.which("pdflatex"):
        print("fig6_wheel: pdflatex not found, skipped")
        return
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", f"-output-directory={folder}", str(source)],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        OUT.mkdir(parents=True, exist_ok=True)
        shutil.copy(Path(folder) / "fig6_wheel.pdf", OUT / "fig6_wheel.pdf")
    print("wrote", OUT / "fig6_wheel.pdf")


if __name__ == "__main__":
    main()
