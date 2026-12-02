"""Write one brutally honest changelog line to /output/entry.txt.

Deterministic, stdlib-only: the entry is a fixed string, so every run
produces byte-identical output.
"""

import os

ENTRY = "[BUG-0712] v3.0.0 - Removed the snooze button. It was never a feature; it was a hostage negotiation with 6:00 a.m."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
