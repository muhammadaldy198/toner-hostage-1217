"""Grader simulation for the printer defence entry."""

import os
import subprocess
import sys
import tempfile


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as out:
        target = os.path.join(out, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=target, PYTHONDONTWRITEBYTECODE="1")
        run = subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
            cwd="/", env=env, capture_output=True, text=True, timeout=60,
        )
        assert run.returncode == 0, run.stderr
        lines = open(target, encoding="utf-8").read().splitlines()
    assert len(lines) == 1 and lines[0].strip()
    print("OK", len(lines[0]), "chars")
    print(lines[0])


if __name__ == "__main__":
    main()
