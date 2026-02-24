#!/usr/bin/env python3
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example06_flag}\n", encoding="utf-8")
FLAG = FLAG_PATH.read_text(encoding="utf-8").strip()


def anchor():
    return "anchor"


BLOCKED = ["import", "os", "system", "subprocess", "eval", "exec"]

print("=== Example 06: Format-string sandbox mistake ===")
print("Goal: read flag.txt")
print("No eval/exec here, but user input is passed to str.format().")
print("Type 'exit' or 'quit' to stop.")

while True:
    try:
        template = input("fmt> ")
    except EOFError:
        print()
        break

    if template.strip().lower() in {"exit", "quit"}:
        break
    if not template.strip():
        continue

    lowered = template.lower()
    if any(token in lowered for token in BLOCKED):
        print("Blocked by filter.")
        continue

    try:
        print("Result:", template.format(anchor))
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
