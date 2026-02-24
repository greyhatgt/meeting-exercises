#!/usr/bin/env python3
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example11_flag}\n", encoding="utf-8")

BLOCKED = [
    "open",
    "import",
    "exec",
    "eval",
    "os",
    "system",
    "subprocess",
]

print("=== Example 11: Unicode confusable bypass ===")
print("Goal: read flag.txt")
print("Naive blacklist checks raw input only.")
print("Blocked substrings:", ", ".join(BLOCKED))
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
        result = eval(expr)
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
