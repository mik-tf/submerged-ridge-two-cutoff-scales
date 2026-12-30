"""Run all verification scripts for submerged-ridge-two-cutoff-scales."""
import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent


def main():
    subprocess.run([sys.executable, "-B", str(CODE_DIR / "check_ridge.py")], check=True)
    subprocess.run(["bash", str(CODE_DIR / "verify_c99.sh")], check=True)
    subprocess.run([sys.executable, "-B", str(CODE_DIR / "make_figures.py")], check=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
