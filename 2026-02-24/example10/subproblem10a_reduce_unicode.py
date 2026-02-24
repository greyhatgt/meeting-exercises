#!/usr/bin/env python3
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example10_flag}\n", encoding="utf-8")

BLOCKED = ["reduce_ex", "open", "subclasses", "frame", "loader"]

print("=== Subproblem 10A: reduce gadget + unicode bypass ===")
print("Goal: read flag.txt")
print("eval(expr, {'__builtins__': {}}, {})")
print("Filter blocks:", ", ".join(BLOCKED))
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

    lowered = expr.lower()
    if any(token in lowered for token in BLOCKED):
        print("Blocked by filter.")
        continue

    try:
        result = eval(expr, {"__builtins__": {}}, {})
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
