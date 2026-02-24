#!/usr/bin/env python3
import os
import shutil
import sys
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example12_flag}\n", encoding="utf-8")

BLOCKED_WORDS = [
    "import",
    "system",
    "subprocess",
    "spawn",
    "posix",
    "eval",
    "exec",
    "open",
]

BLOCKED_EVENTS = {
    "os.system",
    "subprocess.Popen",
    "subprocess.run",
    "subprocess.call",
}


def my_audit_hook(event, _args):
    if event in BLOCKED_EVENTS:
        raise RuntimeError(f"Audit blocked event: {event}")


sys.addaudithook(my_audit_hook)
CAT_BIN = shutil.which("cat") or "cat"
ENV = dict(os.environ)

print("=== Subproblem 12A: Audit bypass + unicode attr ===")
print("Goal: read flag.txt")
print("Audit hook blocks:", ", ".join(sorted(BLOCKED_EVENTS)))
print("Input blocks:", ", ".join(BLOCKED_WORDS))
print("Globals exposed: osmod, wait, env, cat_bin")
print("Type 'exit' or 'quit' to stop.")

safe_globals = {
    "__builtins__": {},
    "osmod": os,
    "wait": os.waitpid,
    "env": ENV,
    "cat_bin": CAT_BIN,
}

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
    if any(token in lowered for token in BLOCKED_WORDS):
        print("Blocked by filter.")
        continue

    try:
        result = eval(expr, safe_globals, {})
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
