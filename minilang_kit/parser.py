"""Recursive-descent parser for MiniLang (Task 2).

Group: 25440189 (B.D.H Madhuranga) & 25440530 (T. Y Hettikankanama)
Variant: d1 = 9, d2 = 0
  - Rule 1: '^' is left-associative (d1 = 9 is odd)
  - Construct A (d1 = 9): comparisons '<=' and '!=' (non-associative)
  - Construct B (d2 = 0): unary minus '-' (tighter than '*' '/', looser than '^')

Left-recursive rules from grammar.ebnf (OrExpr, AndExpr, AddExpr, MulExpr,
PowExpr) are rewritten as iterative while-loops that fold left-to-right into
BinOp nodes, preserving left-associativity without infinite recursion.
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- token helpers ----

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
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar productions ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")
        return node

    def parse_expr(self) -> Node:
        if self.match("KEYWORD", "let"):
            if self.match("KEYWORD", "fun"):
                name = self.expect("IDENT").value
                self.expect("OP", "(")
                param = self.expect("IDENT").value
                self.expect("OP", ")")
                self.expect("OP", "=")
                body = self.parse_expr()
                self.expect("KEYWORD", "in")
                rest = self.parse_expr()
                return FunDef(name, param, body, rest)
            name = self.expect("IDENT").value
            self.expect("OP", "=")
            value = self.parse_expr()
            self.expect("KEYWORD", "in")
            body = self.parse_expr()
            return Let(name, value, body)
        if self.match("KEYWORD", "if"):
            cond = self.parse_expr()
            self.expect("KEYWORD", "then")
            then_branch = self.parse_expr()
            self.expect("KEYWORD", "else")
            else_branch = self.parse_expr()
            return If(cond, then_branch, else_branch)
        return self.parse_or_expr()

    def parse_or_expr(self) -> Node:
        node = self.parse_and_expr()
        while self.match("KEYWORD", "or"):
            right = self.parse_and_expr()
            node = BinOp("or", node, right)
        return node

    def parse_and_expr(self) -> Node:
        node = self.parse_not_expr()
        while self.match("KEYWORD", "and"):
            right = self.parse_not_expr()
            node = BinOp("and", node, right)
        return node

    def parse_not_expr(self) -> Node:
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not_expr())
        return self.parse_comp_expr()

    def parse_comp_expr(self) -> Node:
        left = self.parse_add_expr()
        tok = self.peek()
        if tok.kind == "OP" and tok.value in ("<", "==", "<=", "!="):
            op = self.advance().value
            right = self.parse_add_expr()
            return BinOp(op, left, right)
        return left

    def parse_add_expr(self) -> Node:
        node = self.parse_mul_expr()
        while self.peek().kind == "OP" and self.peek().value in ("+", "-"):
            op = self.advance().value
            right = self.parse_mul_expr()
            node = BinOp(op, node, right)
        return node

    def parse_mul_expr(self) -> Node:
        node = self.parse_unary_expr()
        while self.peek().kind == "OP" and self.peek().value in ("*", "/"):
            op = self.advance().value
            right = self.parse_unary_expr()
            node = BinOp(op, node, right)
        return node

    def parse_unary_expr(self) -> Node:
        if self.match("OP", "-"):
            return Neg(self.parse_unary_expr())
        return self.parse_pow_expr()

    def parse_pow_expr(self) -> Node:
        # Variant Rule 1 (d1 = 9, odd): '^' is left-associative.
        node = self.parse_primary()
        while self.match("OP", "^"):
            right = self.parse_primary()
            node = BinOp("^", node, right)
        return node

    def parse_primary(self) -> Node:
        tok = self.peek()
        if tok.kind == "INT":
            self.advance()
            return Num(int(tok.value))
        if tok.kind == "KEYWORD" and tok.value == "true":
            self.advance()
            return Bool(True)
        if tok.kind == "KEYWORD" and tok.value == "false":
            self.advance()
            return Bool(False)
        if tok.kind == "IDENT":
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)
        if self.match("OP", "("):
            expr = self.parse_expr()
            self.expect("OP", ")")
            return expr
        raise ParseError(tok.line, tok.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
