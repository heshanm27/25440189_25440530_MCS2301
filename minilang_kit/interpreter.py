"""Interpreter for MiniLang (Task 4).

Group: 25440189 (B.D.H Madhuranga) & 25440530 (T. Y Hettikankanama)
Variant: d1 = 9, d2 = 0
  - Construct A (d1 = 9): comparisons '<=' and '!='
  - Construct B (d2 = 0): unary minus Neg

Supports both static ('static') and dynamic ('dynamic') scoping.
Integer division rounds toward zero; division by zero and negative exponents
in '^' raise RuntimeErrorML.
"""
from dataclasses import dataclass
from typing import Any

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import RuntimeErrorML


@dataclass(frozen=True)
class Closure:
    """Runtime representation of a MiniLang function."""
    param: str
    body: Node
    def_env: dict[str, Any]


def div_toward_zero(left: int, right: int) -> int:
    """Integer division rounding toward zero (truncating toward 0)."""
    if right == 0:
        raise RuntimeErrorML("division by zero")
    quotient = abs(left) // abs(right)
    return -quotient if (left < 0) != (right < 0) else quotient


def evaluate(node: Node, env: dict[str, Any], scope: str) -> Any:
    if isinstance(node, Num):
        return node.value

    if isinstance(node, Bool):
        return node.value

    if isinstance(node, Var):
        if node.name not in env:
            raise RuntimeErrorML(f"unbound variable '{node.name}'")
        val = env[node.name]
        if isinstance(val, Closure):
            raise RuntimeErrorML(f"function '{node.name}' cannot be evaluated as a value")
        return val

    if isinstance(node, Neg):
        return -evaluate(node.expr, env, scope)

    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)

    if isinstance(node, BinOp):
        op = node.op
        # Short-circuit boolean operators
        if op == "and":
            left_val = evaluate(node.left, env, scope)
            return bool(left_val and evaluate(node.right, env, scope))
        if op == "or":
            left_val = evaluate(node.left, env, scope)
            return bool(left_val or evaluate(node.right, env, scope))

        left_val = evaluate(node.left, env, scope)
        right_val = evaluate(node.right, env, scope)

        if op == "+":
            return left_val + right_val
        if op == "-":
            return left_val - right_val
        if op == "*":
            return left_val * right_val
        if op == "/":
            return div_toward_zero(left_val, right_val)
        if op == "^":
            if right_val < 0:
                raise RuntimeErrorML("negative exponent in '^'")
            return left_val ** right_val
        if op == "<":
            return left_val < right_val
        if op == "<=":
            return left_val <= right_val
        if op == "==":
            return left_val == right_val
        if op == "!=":
            return left_val != right_val
        raise RuntimeErrorML(f"unsupported operator '{op}'")

    if isinstance(node, Let):
        val = evaluate(node.value, env, scope)
        return evaluate(node.body, {**env, node.name: val}, scope)

    if isinstance(node, If):
        cond_val = evaluate(node.cond, env, scope)
        if cond_val:
            return evaluate(node.then_branch, env, scope)
        return evaluate(node.else_branch, env, scope)

    if isinstance(node, FunDef):
        # Capture the defining environment (immutable copy via dict spread).
        closure = Closure(node.param, node.body, env)
        return evaluate(node.rest, {**env, node.name: closure}, scope)

    if isinstance(node, Call):
        if node.name not in env or not isinstance(env[node.name], Closure):
            raise RuntimeErrorML(f"'{node.name}' is not a callable function")
        fn: Closure = env[node.name]
        arg_val = evaluate(node.arg, env, scope)
        if scope == "static":
            call_env = {**fn.def_env, fn.param: arg_val}
        elif scope == "dynamic":
            call_env = {**env, fn.param: arg_val}
        else:
            raise RuntimeErrorML(f"unknown scoping mode '{scope}'")
        return evaluate(fn.body, call_env, scope)

    raise RuntimeErrorML(f"unknown AST node '{type(node).__name__}'")


def format_value(value: Any) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
