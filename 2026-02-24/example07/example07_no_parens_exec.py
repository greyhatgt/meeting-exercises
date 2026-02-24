#!/usr/bin/env python3
import builtins
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example07_flag}\n", encoding="utf-8")

BLOCKED = ["import", "os", "system", "subprocess", "eval", "exec"]
ALLOWED_BUILTINS = {
    "__build_class__": builtins.__build_class__,
    "print": print,
    "set": set,
    "list": list,
    "tuple": tuple,
    "open": open,
    "input": input,
}

print("=== Example 07: No parentheses allowed ===")
print("Goal: read flag.txt")
print("Submit multi-line Python and end with END on its own line.")
print("Filter blocks '(', ')' plus:", ", ".join(BLOCKED))
print("Type 'exit' or 'quit' at an empty block prompt to stop.")

while True:
    print("--- new block ---")
    lines = []
    terminate = False
    while True:
        try:
            line = input("... ")
        except EOFError:
            print()
            terminate = True
            break

        if not lines and line.strip().lower() in {"exit", "quit"}:
            terminate = True
            break
        if line == "END":
            break
        lines.append(line)

    if terminate:
        break

    code = "\n".join(lines)
    if not code.strip():
        continue

    lowered = code.lower()
    if "(" in code or ")" in code:
        print("Blocked by filter.")
        continue
    if any(token in lowered for token in BLOCKED):
        print("Blocked by filter.")
        continue

    try:
        exec(code, {"__builtins__": ALLOWED_BUILTINS, "__name__": "__main__"}, {})
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
