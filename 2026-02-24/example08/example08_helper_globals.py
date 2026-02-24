#!/usr/bin/env python3
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example08_flag}\n", encoding="utf-8")

HELPER = help
BLOCKED = ["subclasses", "gi_frame", "cr_frame", "reduce_ex", "FileLoader"]

print("=== Example 08: site helper globals leak ===")
print("Goal: read flag.txt")
print("eval(expr, {'__builtins__': {}, 'helper': HELPER}, {})")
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
    if any(token.lower() in lowered for token in BLOCKED):
        print("Blocked by filter.")
        continue

    try:
        result = eval(expr, {"__builtins__": {}, "helper": HELPER}, {})
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
