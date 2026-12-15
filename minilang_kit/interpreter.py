
"""Interpreter for MiniLang (Task 4).

Supports static and dynamic scoping.
"""

from .ast_nodes import (
    Node, Num, Bool, Var, BinOp, Not,
    Let, If, FunDef, Call, Neg, Max
)
from .errors import RuntimeErrorML


def evaluate(node: Node, env: dict, scope: str):

    # Integer
    if isinstance(node, Num):
        return node.value

    # Boolean
    if isinstance(node, Bool):
        return node.value

    # Variable
    if isinstance(node, Var):
        if node.name not in env:
            raise RuntimeErrorML(
                f"undefined variable '{node.name}'"
            )
        return env[node.name]

    # Unary minus
    if isinstance(node, Neg):
        value = evaluate(node.expr, env, scope)

        if isinstance(value, bool) or not isinstance(value, int):
            raise RuntimeErrorML(
                "unary minus requires an integer"
            )

        return -value

    # NOT
    if isinstance(node, Not):
        value = evaluate(node.expr, env, scope)
        return not value

    # Binary operations
    if isinstance(node, BinOp):

        left = evaluate(node.left, env, scope)

        # Short-circuit AND
        if node.op == "and":
            if not left:
                return False
            return bool(evaluate(node.right, env, scope))

        # Short-circuit OR
        if node.op == "or":
            if left:
                return True
            return bool(evaluate(node.right, env, scope))

        right = evaluate(node.right, env, scope)

        if node.op == "+":
            return left + right

        if node.op == "-":
            return left - right

        if node.op == "*":
            return left * right

        if node.op == "/":
            if right == 0:
                raise RuntimeErrorML("division by zero")

            # Integer division rounds toward zero
            return int(left / right)

        if node.op == "^":
            if right < 0:
                raise RuntimeErrorML(
                    "negative exponent"
                )
            return left ** right

        if node.op == "<":
            return left < right

        if node.op == "==":
            return left == right

        if node.op == "xor":
            return bool(left) != bool(right)

        raise RuntimeErrorML(
            f"unknown operator '{node.op}'"
        )

    # MAX operation
    if isinstance(node, Max):
        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)
        return max(left, right)

    # LET expression
    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)

        new_env = env.copy()
        new_env[node.name] = value

        return evaluate(node.body, new_env, scope)

    # IF expression
    if isinstance(node, If):
        condition = evaluate(node.cond, env, scope)

        if condition:
            return evaluate(node.then_branch, env, scope)

        return evaluate(node.else_branch, env, scope)

    # FUNCTION DEFINITION (NON-RECURSIVE)
    if isinstance(node, FunDef):

        # Save the environment where the function was defined.
        # Do not add the function itself to this environment.
        closure_env = env.copy()

        function = {
            "name": node.name,
            "param": node.param,
            "body": node.body,
            "closure": closure_env
        }

        # Make the function available after 'in'.
        new_env = env.copy()
        new_env[node.name] = function

        return evaluate(node.rest, new_env, scope)

    # FUNCTION CALL
    if isinstance(node, Call):

        if node.name not in env:
            raise RuntimeErrorML(
                f"undefined function '{node.name}'"
            )

        function = env[node.name]

        if not isinstance(function, dict) or "body" not in function:
            raise RuntimeErrorML(
                f"'{node.name}' is not a function"
            )

        argument = evaluate(node.arg, env, scope)

        # Choose the correct environment.
        if scope == "static":
            call_env = function["closure"].copy()
        else:
            call_env = env.copy()

        # Prevent recursive access to the function itself.
        call_env.pop(node.name, None)

        # Add the function parameter.
        call_env[function["param"]] = argument

        return evaluate(
            function["body"],
            call_env,
            scope
        )

    raise RuntimeErrorML(
        f"unknown expression type: {type(node).__name__}"
    )


def format_value(value) -> str:
    """Print values as required: 7, true or false."""

    if isinstance(value, bool):
        return "true" if value else "false"

    return str(value)

