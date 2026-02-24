#!/usr/bin/env python3
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example02_flag}\n", encoding="utf-8")

BLOCKED = [
    "import",
    "os",
    "system",
    "subprocess",
    "open",
    "eval",
    "exec",
    "getattr",
    "vars",
]

print("=== Subproblem 02B: No quotes allowed ===")
print("Goal: read flag.txt")
print("Filter blocks:", ", ".join(BLOCKED))
print("Extra rule: input may not contain single or double quotes.")
print("Type 'exit' or 'quit' to stop.")

while True:
    try:
        expr = input(">>> ")
    except EOFError:
        print()
        break

    if expr.strip().lower() in {"exit", "quit"}:
        break
    if not expr.strip():
        continue

    if "'" in expr or '"' in expr:
        print("Blocked by quote filter.")
        continue

    lowered = expr.lower()
    if any(token in lowered for token in BLOCKED):
        print("Blocked by filter.")
        continue

    try:
        result = eval(expr)
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
