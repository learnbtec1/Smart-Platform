import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent.parent
out = here / "test_run_output.txt"


def main():
    cmd = [sys.executable, "-m", "pytest", str(here / "tests"), "-q", "-r", "a"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        with open(out, "w", encoding="utf-8") as f:
            f.write("COMMAND: " + " ".join(cmd) + "\n\n")
            f.write("RETURNCODE: " + str(proc.returncode) + "\n\n")
            f.write("STDOUT:\n")
            f.write(proc.stdout or "")
            f.write("\n\nSTDERR:\n")
            f.write(proc.stderr or "")
        return proc.returncode
    except Exception as e:
        with open(out, "w", encoding="utf-8") as f:
            f.write("Exception running pytest: " + str(e))
        return 2


if __name__ == "__main__":
    sys.exit(main())
