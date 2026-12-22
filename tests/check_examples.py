"""Rerun the two 72Ge examples and compare with the values quoted in the paper.

Usage (from the repository root):  python tests/check_examples.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "long": ["1.410", "1.056 ± 0.080", "1.335 ± 0.030", "1.440", "24.411 ± 0.715"],
    "short": ["3.175", "1.862 ± 0.188", "1.705 ± 0.038", "3.387", "25.031 ± 1.682"],
}
PATTERNS = [r"σ_true  \(std of τ\)\s+(\S+) ms", r"σ_fit   \(mean fit error\)\s+(\S+ ± \S+) ms",
            r"ρ = σ_true / σ_fit\s+(\S+ ± \S+) \(MC\)", r"σ_corr = σ_fit\(real\) × ρ = (\S+) ms",
            r"T½ \(rest\) = (\S+ ± \S+) ms"]


def main():
    ok = True
    for setting, expected in EXPECTED.items():
        subprocess.run([sys.executable, "-m", "rionds", f"examples/params_72ge_{setting}.toml"], cwd=ROOT,
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        text = (ROOT / f"out/72ge_{setting}/72ge_{setting}_summary.txt").read_text()
        found = [re.search(p, text).group(1) for p in PATTERNS]
        match = found == expected
        ok &= match
        print(f"{setting}: {'OK' if match else 'DIFFERENT'}  {found}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
