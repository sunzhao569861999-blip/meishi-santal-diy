"""Validate the perfume formula: sums, dilution, maceration, patch test."""

import os
import re
import subprocess
import sys
import tempfile


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        run = subprocess.run([sys.executable, os.path.join(here, "main.py")],
                             env=env, capture_output=True, text=True)
        assert run.returncode == 0, run.stderr
        text = open(os.path.join(tmp, "entry.txt"), encoding="utf-8").read()

    grams = [float(g) for g in re.findall(r"^\s+.+?\s+(\d+\.\d\d) g\s+\(", text, re.M)]
    assert len(grams) >= 8, f"only {len(grams)} ingredients listed"
    total = round(sum(grams), 2)
    assert total == 10.00, f"concentrate sums to {total} g, expected 10.00 g"
    for required in ("DILUTION", "20%", "MACERATION", "PATCH TEST",
                     "24 hours", "flammable", "not the commercial formula"):
        assert required in text, f"missing: {required}"
    print(f"OK: {len(grams)} ingredients sum to {total:.2f} g; "
          "dilution, maceration and patch test present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
