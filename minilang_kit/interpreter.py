
"""
Interpreter for MiniLang (Task 4).

Group: 25440189 (B.D.H Madhuranga) & 25440530 (T. Y Hettikankanama)
Variant: d1 = 9, d2 = 0

Construct A (d1 = 9):
    - <= : Less than or equal comparison
    - != : Not equal comparison

Construct B (d2 = 0):
    - Neg : Unary minus (negative numbers)

Supports:
    - Static scoping
    - Dynamic scoping

Special rules:
    - Integer division rounds toward zero.
    - Division by zero raises RuntimeErrorML.
    - Negative exponents raise RuntimeErrorML.
"""

# dataclass helps us create simple classes for storing data.
from dataclasses import dataclass

# Any allows variables to store different types of values.
from typing import Any

# Import all AST node classes.
# These represent the different parts of a MiniLang program.
from .ast_nodes import (
    BinOp, Bool, Call, FunDef, If, Let,
    Neg, Node, Not, Num, Var
)

# Custom error class used by our MiniLang interpreter.
from .errors import RuntimeErrorML


# --------------------------------------------------
# CLOSURE
# --------------------------------------------------

@dataclass(frozen=True)
class Closure:
    """
    A Closure represents a function during program execution.

    A closure stores three important things:

    param:
        The function parameter (input variable).

    body:
        The function's instructions.

    def_env:
        The environment where the function was originally defined.

    The defining environment is important for static scoping.
    """

    param: str
    body: Node
    def_env: dict[str, Any]


# --------------------------------------------------
# INTEGER DIVISION
# --------------------------------------------------

def div_toward_zero(left: int, right: int) -> int:
    """
    Performs integer division and rounds toward zero.

    Python normally rounds negative integer division down.

    Example:
        Python: -7 // 2 = -4
        MiniLang: -7 / 2 = -3

    We use absolute values to calculate the quotient,
    then apply the correct negative sign.

    If the divisor is zero, we raise a MiniLang error.
    """

    if right == 0:
        raise RuntimeErrorML("division by zero")

    # Divide positive values to get the whole-number quotient.
    quotient = abs(left) // abs(right)

    # Apply a negative sign if only one operand is negative.
    return -quotient if (left < 0) != (right < 0) else quotient


# --------------------------------------------------
# MAIN INTERPRETER / EVALUATION FUNCTION
# --------------------------------------------------

def evaluate(node: Node, env: dict[str, Any], scope: str) -> Any:
    """
    Evaluates an Abstract Syntax Tree (AST) node.

    Parameters:
        node:
            The AST node that needs to be executed.

        env:
            Environment (dictionary) containing variable names
            and their current values or functions.

        scope:
            Determines how variables are accessed inside functions.

            'static'  = Static / lexical scoping
            'dynamic' = Dynamic scoping

    Returns:
        The result of evaluating the AST node.
    """

    # --------------------------------------------------
    # 1. NUMBER
    # --------------------------------------------------

    # If the node represents a number, return its value.
    # Example: 10 returns 10.
    if isinstance(node, Num):
        return node.value

    # --------------------------------------------------
    # 2. BOOLEAN
    # --------------------------------------------------

    # If the node represents true or false,
    # return the stored Boolean value.
    if isinstance(node, Bool):
        return node.value

    # --------------------------------------------------
    # 3. VARIABLE
    # --------------------------------------------------

    if isinstance(node, Var):

        # Check whether the variable exists in the environment.
        if node.name not in env:
            raise RuntimeErrorML(f"unbound variable '{node.name}'")

        # Get the variable's stored value.
        val = env[node.name]

        # A function cannot be used directly as a normal value.
        if isinstance(val, Closure):
            raise RuntimeErrorML(
                f"function '{node.name}' cannot be evaluated as a value"
            )

        return val

    # --------------------------------------------------
    # 4. UNARY MINUS (CONSTRUCT B)
    # --------------------------------------------------

    # Neg represents a negative operation.
    # First evaluate the expression, then change its sign.
    #
    # Example:
    #     -5 = -5
    #     -(3 + 2) = -5
    if isinstance(node, Neg):
        return -evaluate(node.expr, env, scope)

    # --------------------------------------------------
    # 5. BOOLEAN NOT
    # --------------------------------------------------

    # NOT reverses a Boolean value.
    #
    # Example:
    #     not true  = false
    #     not false = true
    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)

    # --------------------------------------------------
    # 6. BINARY OPERATIONS
    # --------------------------------------------------

    if isinstance(node, BinOp):

        # Get the operator, such as +, -, *, /, <= or !=.
        op = node.op

        # ----------------------------------------------
        # SHORT-CIRCUIT AND
        # ----------------------------------------------

        # AND:
        # If the left side is false, there is no need
        # to evaluate the right side.
        #
        # Example:
        #     false and something
        #     Result: false
        if op == "and":
            left_val = evaluate(node.left, env, scope)
            return bool(left_val and evaluate(node.right, env, scope))

        # ----------------------------------------------
        # SHORT-CIRCUIT OR
        # ----------------------------------------------

        # OR:
        # If the left side is true, there is no need
        # to evaluate the right side.
        #
        # Example:
        #     true or something
        #     Result: true
        if op == "or":
            left_val = evaluate(node.left, env, scope)
            return bool(left_val or evaluate(node.right, env, scope))

        # Evaluate both sides for other operators.
        left_val = evaluate(node.left, env, scope)
        right_val = evaluate(node.right, env, scope)

        # ----------------------------------------------
        # ARITHMETIC OPERATORS
        # ----------------------------------------------

        # Addition: 5 + 3 = 8
        if op == "+":
            return left_val + right_val

        # Subtraction: 5 - 3 = 2
        if op == "-":
            return left_val - right_val

        # Multiplication: 5 * 3 = 15
        if op == "*":
            return left_val * right_val

        # Division:
        # Uses our custom function to round toward zero.
        if op == "/":
            return div_toward_zero(left_val, right_val)

        # Power: 2 ^ 3 = 8
        if op == "^":

            # MiniLang does not allow negative exponents.
            if right_val < 0:
                raise RuntimeErrorML("negative exponent in '^'")

            return left_val ** right_val

        # ----------------------------------------------
        # COMPARISON OPERATORS
        # ----------------------------------------------

        # Less than: 3 < 5 = true
        if op == "<":
            return left_val < right_val

        # CONSTRUCT A:
        # Less than or equal: 5 <= 5 = true
        if op == "<=":
            return left_val <= right_val

        # Equality: 5 == 5 = true
        if op == "==":
            return left_val == right_val

        # CONSTRUCT A:
        # Not equal: 5 != 3 = true
        if op == "!=":
            return left_val != right_val

        # If the operator is not supported, raise an error.
        raise RuntimeErrorML(f"unsupported operator '{op}'")

    # --------------------------------------------------
    # 7. LET EXPRESSION
    # --------------------------------------------------

    # Let creates a new variable and assigns a value.
    #
    # Example:
    #     let x = 10 in x + 5
    #
    # First calculate 10.
    # Then create a new environment containing x = 10.
    # Finally evaluate x + 5 using that environment.
    if isinstance(node, Let):

        val = evaluate(node.value, env, scope)

        # Create a new environment instead of changing
        # the original environment.
        new_env = {**env, node.name: val}

        return evaluate(node.body, new_env, scope)

    # --------------------------------------------------
    # 8. IF / ELSE EXPRESSION
    # --------------------------------------------------

    # Evaluates a condition and executes the matching branch.
    #
    # Example:
    #     if 5 < 10 then 100 else 200
    #
    # Result: 100
    if isinstance(node, If):

        # Evaluate the condition first.
        cond_val = evaluate(node.cond, env, scope)

        # If the condition is true, execute then_branch.
        if cond_val:
            return evaluate(node.then_branch, env, scope)

        # Otherwise, execute else_branch.
        return evaluate(node.else_branch, env, scope)

    # --------------------------------------------------
    # 9. FUNCTION DEFINITION
    # --------------------------------------------------

    # FunDef creates a new function.
    #
    # Example:
    #     fun square(x) = x * x in square(5)
    #
    # A closure stores the function body, parameter,
    # and the environment where it was defined.
    if isinstance(node, FunDef):

        # Create a closure using the current environment.
        closure = Closure(node.param, node.body, env)

        # Add the function to a new environment.
        # Then evaluate the remaining program.
        return evaluate(
            node.rest,
            {**env, node.name: closure},
            scope
        )

    # --------------------------------------------------
    # 10. FUNCTION CALL
    # --------------------------------------------------

    # Call executes an already-defined function.
    #
    # Example:
    #     square(5)
    if isinstance(node, Call):

        # Check whether the function exists and is callable.
        if node.name not in env or not isinstance(env[node.name], Closure):
            raise RuntimeErrorML(
                f"'{node.name}' is not a callable function"
            )

        # Retrieve the function's closure.
        fn: Closure = env[node.name]

        # Evaluate the argument before calling the function.
        arg_val = evaluate(node.arg, env, scope)

        # ----------------------------------------------
        # STATIC SCOPING
        # ----------------------------------------------

        # Static scoping uses the environment where
        # the function was originally defined.
        #
        # This environment is stored in fn.def_env.
        if scope == "static":

            call_env = {
                **fn.def_env,
                fn.param: arg_val
            }

        # ----------------------------------------------
        # DYNAMIC SCOPING
        # ----------------------------------------------

        # Dynamic scoping uses the environment where
        # the function is currently called.
        #
        # This environment is the current env.
        elif scope == "dynamic":

            call_env = {
                **env,
                fn.param: arg_val
            }

        else:
            # Invalid scoping mode.
            raise RuntimeErrorML(
                f"unknown scoping mode '{scope}'"
            )

        # Execute the function body using the selected environment.
        return evaluate(fn.body, call_env, scope)

    # --------------------------------------------------
    # 11. UNKNOWN AST NODE
    # --------------------------------------------------

    # If none of the supported AST node types match,
    # the interpreter cannot execute this node.
    raise RuntimeErrorML(
        f"unknown AST node '{type(node).__name__}'"
    )


# --------------------------------------------------
# FORMAT OUTPUT
# --------------------------------------------------

def format_value(value: Any) -> str:
    """
    Converts the final result into the required output format.

    Boolean values:
        True  -> true
        False -> false

    Integer values:
        7 -> 7
    """

    if isinstance(value, bool):
        return "true" if value else "false"

    return str(value)
