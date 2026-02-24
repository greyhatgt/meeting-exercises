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
    "popen",
    "open",
    "eval",
    "exec",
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

print("=== Example 12: Audit-hook bypass (posix_spawn) ===")
print("Goal: read flag.txt")
print("Audit hook blocks:", ", ".join(sorted(BLOCKED_EVENTS)))
print("Input also blacklists:", ", ".join(BLOCKED_WORDS))
print("Globals exposed: spawn, spawnp, wait, env, cat_bin")
print("Type 'exit' or 'quit' to stop.")

safe_globals = {
    "__builtins__": {},
    "spawn": os.posix_spawn,
    "spawnp": os.posix_spawnp,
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
