"""found(): verbatim match, or a stated rounding of a more precise source number. usage: python3 tools/test_check_numbers.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_numbers import found, norm  # noqa: E402

cases = [
    ("0.911", "fp32 0.9107", True),     # stated rounding
    ("0.91", "fp32 0.9107", True),
    ("0.911", "INT8 0.9097", False),
    ("0.912", "fp32 0.9107", False),
    ("344.8", "344.85", False),         # half-up gives 344.9
    ("1.38", "1.38 ms", True),          # verbatim
    ("500", "499.5", False),            # whole numbers never by rounding
    ("6275", norm("6,275.4"), False),
    ("6275", norm("6,275 / 6,275"), True),
    ("0.001", norm("\u0394 \u22120.0010"), False),  # a negative source number is not a match
]
bad = [(n, src, want) for n, src, want in cases if found(n, src) != want]
for c in bad:
    print("FAIL", c)
print(f"{len(cases) - len(bad)}/{len(cases)} cases ok")
sys.exit(1 if bad else 0)
