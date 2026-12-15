
"""Type checker for MiniLang (Task 3).

The environment maps variable names to their types.
The type checker returns the type of each expression.
"""

from .ast_nodes import (
    Node, Num, Bool, Var, BinOp, Not,
    Let, If, FunDef, Call, Max
)
from .errors import TypeCheckError


INT = "int"
BOOL = "bool"
FUN = "int -> int"


def type_of(node: Node, env: dict[str, str]) -> str:

    # Integer
    if isinstance(node, Num):
        return INT

    # Boolean
    if isinstance(node, Bool):
        return BOOL

    # Variable
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(
                f"undefined variable '{node.name}'"
            )
        return env[node.name]

    # Binary operations
    if isinstance(node, BinOp):
        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)

        # Arithmetic operators
        if node.op in ("+", "-", "*", "/", "^"):
            if left_type != INT or right_type != INT:
                raise TypeCheckError(
                    f"operator '{node.op}' requires integer operands"
                )
            return INT

        # Less-than comparison
        if node.op == "<":
            if left_type != INT or right_type != INT:
                raise TypeCheckError(
                    "operator '<' requires integer operands"
                )
            return BOOL

        # Equality comparison
        if node.op == "==":
            if left_type != right_type:
                raise TypeCheckError(
                    "operator '==' requires operands of the same type"
                )
            if left_type not in (INT, BOOL):
                raise TypeCheckError(
                    "operator '==' requires integer or boolean operands"
                )
            return BOOL

        # Boolean operators
        if node.op in ("and", "or", "xor"):
            if left_type != BOOL or right_type != BOOL:
                raise TypeCheckError(
                    f"operator '{node.op}' requires boolean operands"
                )
            return BOOL

        raise TypeCheckError(
            f"unknown operator '{node.op}'"
        )

    # NOT operation
    if isinstance(node, Not):
        expr_type = type_of(node.expr, env)

        if expr_type != BOOL:
            raise TypeCheckError(
                "operator 'not' requires a boolean operand"
            )

        return BOOL

    # LET expression
    if isinstance(node, Let):
        value_type = type_of(node.value, env)

        new_env = env.copy()
        new_env[node.name] = value_type

        return type_of(node.body, new_env)

    # IF expression
    if isinstance(node, If):
        condition_type = type_of(node.cond, env)

        if condition_type != BOOL:
            raise TypeCheckError(
                "if condition must be boolean"
            )

        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)

        if then_type != else_type:
            raise TypeCheckError(
                "if branches must have the same type"
            )

        return then_type

    # FUNCTION DEFINITION (NON-RECURSIVE)
    if isinstance(node, FunDef):

        # Create a separate environment for the function body.
        # The function name is deliberately NOT added here.
        new_env = env.copy()

        # Add the function parameter.
        new_env[node.param] = INT

        # Check the function body.
        body_type = type_of(node.body, new_env)

        # Function body must return an integer.
        if body_type != INT:
            raise TypeCheckError(
                "function body must return an integer"
            )

        # Make the function available only in the expression
        # following 'in'.
        rest_env = env.copy()
        rest_env[node.name] = FUN

        return type_of(node.rest, rest_env)

    # FUNCTION CALL
    if isinstance(node, Call):

        if node.name not in env:
            raise TypeCheckError(
                f"undefined function '{node.name}'"
            )

        if env[node.name] != FUN:
            raise TypeCheckError(
                f"'{node.name}' is not a function"
            )

        argument_type = type_of(node.arg, env)

        if argument_type != INT:
            raise TypeCheckError(
                "function argument must be an integer"
            )

        return INT

    # MAX OPERATION
    if isinstance(node, Max):
        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)

        if left_type != INT or right_type != INT:
            raise TypeCheckError(
                "max requires integer arguments"
            )

        return INT

    raise TypeCheckError(
        f"unknown expression type: {type(node).__name__}"
    )


def check(node: Node) -> str:
    return type_of(node, {})
