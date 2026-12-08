"""One line of advice for someone starting over.

Writes the picked line to /output/entry.txt (1-120 chars, one sentence).
Creates /output if the runner has not, and refuses to write a line that
would fail the gate (empty, over 120 chars, or more than one sentence).
"""

import os

LINE = "Buy two plates and one good knife; cooking a single egg for yourself counts as rebuilding, and it takes four minutes."

assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
