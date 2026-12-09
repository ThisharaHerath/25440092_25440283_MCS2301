"""Recursive-descent parser for MiniLang.

The methods follow grammar.ebnf. Repeated operators at the same precedence
level are parsed with loops (left-associative); exponentiation uses
right-recursion (right-associative).
"""
from .ast_nodes import (
    Node, Num, Bool, Var, BinOp, Not, Let, If, FunDef, Call, Max
)
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")
        return node

    def parse_expr(self) -> Node:
        if self.match("KEYWORD", "let"):
            return self.parse_let_after_keyword()
        if self.match("KEYWORD", "if"):
            return self.parse_if_after_keyword()
        return self.parse_or()

    def parse_let_after_keyword(self) -> Node:
        # LetExpr = "let", ("fun", IDENT, "(", IDENT, ")", "=",
        #                      Expr, "in", Expr
        #                    | IDENT, "=", Expr, "in", Expr)
        if self.match("KEYWORD", "fun"):
            name = self.expect("IDENT").value
            self.expect("OP", "(")
            param = self.expect("IDENT").value
            self.expect("OP", ")")
            self.expect("OP", "=")
            function_body = self.parse_expr()
            self.expect("KEYWORD", "in")
            rest = self.parse_expr()
            return FunDef(name, param, function_body, rest)

        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        body = self.parse_expr()
        return Let(name, value, body)

    def parse_if_after_keyword(self) -> Node:
        # IfExpr = "if", Expr, "then", Expr, "else", Expr
        condition = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        else_branch = self.parse_expr()
        return If(condition, then_branch, else_branch)

    def parse_or(self) -> Node:
        node = self.parse_xor()
        while self.match("KEYWORD", "or"):
            right = self.parse_xor()
            node = BinOp("or", node, right)
        return node

    def parse_xor(self) -> Node:
        node = self.parse_and()
        while self.match("KEYWORD", "xor"):
            right = self.parse_and()
            node = BinOp("xor", node, right)
        return node

    def parse_and(self) -> Node:
        node = self.parse_not()
        while self.match("KEYWORD", "and"):
            right = self.parse_not()
            node = BinOp("and", node, right)
        return node

    def parse_not(self) -> Node:
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_compare()

    def parse_compare(self) -> Node:
        node = self.parse_add()
        if self.match("OP", "<"):
            return BinOp("<", node, self.parse_add())
        if self.match("OP", "=="):
            return BinOp("==", node, self.parse_add())
        return node

    def parse_add(self) -> Node:
        node = self.parse_mul()
        while self.check("OP", "+") or self.check("OP", "-"):
            op = self.advance().value
            node = BinOp(op, node, self.parse_mul())
        return node

    def parse_mul(self) -> Node:
        node = self.parse_power()
        while self.check("OP", "*") or self.check("OP", "/"):
            op = self.advance().value
            node = BinOp(op, node, self.parse_power())
        return node

    def parse_power(self) -> Node:
        # Right recursion makes ^ right-associative for this group's d1 = 2.
        node = self.parse_atom()
        if self.match("OP", "^"):
            return BinOp("^", node, self.parse_power())
        return node

    def parse_atom(self) -> Node:
        if self.check("INT"):
            return Num(int(self.advance().value))

        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)

        if self.match("KEYWORD", "max"):
            self.expect("OP", "(")
            left = self.parse_expr()
            self.expect("OP", ",")
            right = self.parse_expr()
            self.expect("OP", ")")
            return Max(left, right)

        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)

        if self.match("OP", "("):
            node = self.parse_expr()
            self.expect("OP", ")")
            return node

        tok = self.peek()
        raise ParseError(tok.line, tok.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()