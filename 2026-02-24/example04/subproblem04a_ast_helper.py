#!/usr/bin/env python3
import ast
import os
from pathlib import Path

try:
    import readline
except ImportError:
    readline = None

FLAG_PATH = Path(__file__).with_name("flag.txt")
os.chdir(Path(__file__).parent)
FLAG_PATH.write_text("flag{example04_flag}\n", encoding="utf-8")

ALLOWED_NODES = {
    ast.Expression,
    ast.Call,
    ast.Name,
    ast.Load,
    ast.Constant,
    ast.Attribute,
    ast.Subscript,
}

BAD_NAMES = {"eval", "exec", "open", "input", "compile", "__import__"}
BLOCKED = ["subclasses", "gi_frame", "cr_frame", "reduce_ex"]

print("=== Subproblem 04A: AST + helper globals ===")
print("Goal: read flag.txt")
print("AST filter allows only a small expression subset.")
print("Raw filter blocks:", ", ".join(BLOCKED))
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
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as exc:
        print("Syntax error:", exc)
        continue

    blocked = False
    for node in ast.walk(tree):
        if type(node) not in ALLOWED_NODES:
            print("Blocked node:", type(node).__name__)
            blocked = True
            break
        if isinstance(node, ast.Name) and node.id in BAD_NAMES:
            print("Blocked name:", node.id)
            blocked = True
            break

    if blocked:
        continue

    try:
        result = eval(compile(tree, "<expr>", "eval"), {"__builtins__": {}, "helper": help}, {})
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
