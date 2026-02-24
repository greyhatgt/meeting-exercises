#!/usr/bin/env python3
import atexit
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example09_flag}\n", encoding="utf-8")


async def leak_async():
    return 1337


LEAK = leak_async()
atexit.register(LEAK.close)

BLOCKED = ["gi_frame", "ag_frame", "subclasses", "FileLoader", "load_module"]

print("=== Example 09: Coroutine frame leak ===")
print("Goal: read flag.txt")
print("eval(expr, {'__builtins__': {}, 'leak': LEAK}, {})")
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
        result = eval(expr, {"__builtins__": {}, "leak": LEAK}, {})
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
