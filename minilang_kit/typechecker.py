"""Type checker for MiniLang (Task 3).

Group: 25440189 (B.D.H Madhuranga) & 25440530 (T. Y Hettikankanama)
Variant: d1 = 9, d2 = 0
  - Construct A (d1 = 9): '<=' (int x int -> bool) and '!=' (int x int -> bool
    or bool x bool -> bool)
  - Construct B (d2 = 0): unary minus Neg (int -> int)

Follows the attribute grammar: `env` is the inherited attribute mapping each
in-scope identifier to its type ('int', 'bool', or 'int -> int'), and the
return value of `type_of` is the synthesised `type` attribute.
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

ARITH_OPS = {"+", "-", "*", "/", "^"}
INT_COMP_OPS = {"<", "==", "<="}
BOOL_OPS = {"and", "or"}


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT

    if isinstance(node, Bool):
        return BOOL

    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        var_type = env[node.name]
        if var_type == FUN:
            raise TypeCheckError(
                f"function '{node.name}' cannot be used as a value without calling it"
            )
        return var_type

    if isinstance(node, Neg):
        operand_type = type_of(node.expr, env)
        if operand_type != INT:
            raise TypeCheckError(
                f"unary '-' expects int operand, got {operand_type}"
            )
        return INT

    if isinstance(node, Not):
        operand_type = type_of(node.expr, env)
        if operand_type != BOOL:
            raise TypeCheckError(
                f"'not' expects bool operand, got {operand_type}"
            )
        return BOOL

    if isinstance(node, BinOp):
        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)
        op = node.op

        if op in ARITH_OPS:
            if left_type != INT or right_type != INT:
                raise TypeCheckError(
                    f"operator '{op}' expects int operands, got {left_type} and {right_type}"
                )
            return INT

        if op in INT_COMP_OPS:
            if left_type != INT or right_type != INT:
                raise TypeCheckError(
                    f"operator '{op}' expects int operands, got {left_type} and {right_type}"
                )
            return BOOL

        if op == "!=":
            if left_type == right_type and left_type in (INT, BOOL):
                return BOOL
            raise TypeCheckError(
                f"operator '!=' expects two int or two bool operands, got {left_type} and {right_type}"
            )

        if op in BOOL_OPS:
            if left_type != BOOL or right_type != BOOL:
                raise TypeCheckError(
                    f"operator '{op}' expects bool operands, got {left_type} and {right_type}"
                )
            return BOOL

        raise TypeCheckError(f"unsupported operator '{op}'")

    if isinstance(node, Let):
        val_type = type_of(node.value, env)
        body_env = {**env, node.name: val_type}
        return type_of(node.body, body_env)

    if isinstance(node, If):
        cond_type = type_of(node.cond, env)
        if cond_type != BOOL:
            raise TypeCheckError(
                f"'if' condition must be bool, got {cond_type}"
            )
        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError(
                f"'if' branches must have the same type, got {then_type} and {else_type}"
            )
        return then_type

    if isinstance(node, FunDef):
        # Functions take one int parameter, return int, and are not recursive.
        body_env = {**env, node.param: INT}
        body_type = type_of(node.body, body_env)
        if body_type != INT:
            raise TypeCheckError(
                f"function '{node.name}' body must return int, got {body_type}"
            )
        rest_env = {**env, node.name: FUN}
        return type_of(node.rest, rest_env)

    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        callee_type = env[node.name]
        if callee_type != FUN:
            raise TypeCheckError(
                f"'{node.name}' is not a function (has type {callee_type})"
            )
        arg_type = type_of(node.arg, env)
        if arg_type != INT:
            raise TypeCheckError(
                f"function '{node.name}' expects int argument, got {arg_type}"
            )
        return INT

    raise TypeCheckError(f"unknown AST node '{type(node).__name__}'")


def check(node: Node) -> str:
    return type_of(node, {})
