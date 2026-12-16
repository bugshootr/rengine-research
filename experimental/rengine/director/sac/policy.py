"""Static policy for director-written programs (search as code).

Threat model: an LLM that makes mistakes or is steered by hostile web text, not a determined
human attacker. The AST check is the first layer; the second is the restricted builtins in
worker.py; the third is the child process with resource limits, a wall-clock kill and no
direct file or network API (everything goes through parent-mediated calls). This is defense in
depth for experiments, not a hardened security boundary. Do not run programs from untrusted
humans with it."""
from __future__ import annotations

import ast

MAX_SOURCE_CHARS = 20000

FORBIDDEN_NAMES = frozenset({
    "exec", "eval", "compile", "open", "input", "breakpoint", "__import__", "globals", "locals",
    "vars", "dir", "getattr", "setattr", "delattr", "hasattr", "type", "object", "memoryview",
    "help", "exit", "quit", "super", "classmethod", "staticmethod", "property", "id",
    "bytearray", "callable"})

# str.format and format_map can reach attributes through the format mini-language.
FORBIDDEN_ATTRS = frozenset({"format", "format_map", "mro", "gi_frame", "gi_code", "cr_frame",
                             "f_globals", "f_locals", "f_builtins", "tb_frame"})

FORBIDDEN_NODES = (ast.Import, ast.ImportFrom, ast.ClassDef, ast.AsyncFunctionDef, ast.Await,
                   ast.AsyncFor, ast.AsyncWith, ast.Global, ast.Nonlocal, ast.Yield,
                   ast.YieldFrom, ast.Delete)


class PolicyError(ValueError):
    pass


def check_program(src: str) -> ast.Module:
    """Parse and vet a program. Returns the tree, or raises PolicyError with one reason."""
    if not isinstance(src, str) or not src.strip():
        raise PolicyError("empty program")
    if len(src) > MAX_SOURCE_CHARS:
        raise PolicyError(f"program longer than {MAX_SOURCE_CHARS} characters")
    if "\x00" in src:
        raise PolicyError("NUL character in program")
    try:
        tree = ast.parse(src, mode="exec")
    except SyntaxError as e:
        raise PolicyError(f"syntax error line {e.lineno}: {e.msg}") from None
    for node in ast.walk(tree):
        if isinstance(node, FORBIDDEN_NODES):
            raise PolicyError(f"{type(node).__name__} is not allowed (line {node.lineno})")
        if isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES or (node.id.startswith("__")):
                raise PolicyError(f"name '{node.id}' is not allowed (line {node.lineno})")
        elif isinstance(node, ast.Attribute):
            if node.attr.startswith("_") or node.attr in FORBIDDEN_ATTRS:
                raise PolicyError(f"attribute '{node.attr}' is not allowed (line {node.lineno})")
        elif isinstance(node, ast.arg) and node.arg.startswith("__"):
            raise PolicyError(f"argument '{node.arg}' is not allowed (line {node.lineno})")
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) \
                and len(node.value) > 4000:
            raise PolicyError(f"string literal over 4000 characters (line {node.lineno})")
    return tree
