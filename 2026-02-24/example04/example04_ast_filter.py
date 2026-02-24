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
    ast.Store,
    ast.Constant,
    ast.Attribute,
    ast.Subscript,
    ast.Tuple,
    ast.List,
    ast.ListComp,
    ast.comprehension,
    ast.Compare,
    ast.Eq,
    ast.BinOp,
    ast.UnaryOp,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.Mod,
    ast.Pow,
    ast.USub,
    ast.UAdd,
    ast.Slice,
    ast.Index,
}

BAD_NAMES = {"eval", "exec", "open", "input", "compile", "__import__"}

print("=== Example 04: AST allowlist (flawed) ===")
print("Goal: read flag.txt")
print("Only selected AST node types are allowed.")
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
        result = eval(compile(tree, "<expr>", "eval"), {"__builtins__": {}}, {})
        print("Result:", result)
    except Exception as exc:
        print("Error:", type(exc).__name__, exc)
