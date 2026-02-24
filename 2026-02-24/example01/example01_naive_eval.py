#!/usr/bin/env python3
import os
from pathlib import Path
try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example01_flag}\n", encoding="utf-8")

print("=== Example 01: Run Python as a Service ===")
print("Goal: read flag.txt")
print("Don't want to run python on your own computer? We'll run it for you!")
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

    try:
        result = eval(expr)
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
