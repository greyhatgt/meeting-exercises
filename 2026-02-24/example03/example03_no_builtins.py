#!/usr/bin/env python3
import os
from pathlib import Path
try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example03_flag}\n", encoding="utf-8")

print("=== Example 03: Empty __builtins__ ===")
print("Goal: read flag.txt")
print("This jail runs eval(expr, {'__builtins__': {}}, {}).")
print("No blacklist. Only builtins were removed.")
print("Type 'exit' or 'quit' to stop.")

safe_globals = {"__builtins__": {}}
safe_locals = {}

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
        result = eval(expr, safe_globals, safe_locals)
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
