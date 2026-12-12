import re
from typing import List, Union

Token = Union[str, float]


def tokenize(expr: str) -> List[Token]:
    tokens = []
    i = 0
    n = len(expr)
    while i < n:
        char = expr[i]
        if char.isspace():
            i += 1
            continue
        if char.isdigit() or (char == '.' and i + 1 < n and expr[i+1].isdigit()):
            # number (integer or decimal)
            j = i
            while j < n and (expr[j].isdigit() or expr[j] == '.'):
                j += 1
            try:
                tokens.append(float(expr[i:j]))
            except ValueError:
                raise ValueError("invalid expression")
            i = j
        elif char in '+-*/()':
            tokens.append(char)
            i += 1
        else:
            raise ValueError("invalid expression")
    return tokens


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def peek(self) -> Token:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def consume(self) -> Token:
        token = self.peek()
        if token is None:
            raise ValueError("invalid expression")
        self.pos += 1
        return token

    def parse(self) -> float:
        if not self.tokens:
            raise ValueError("invalid expression")
        result = self.expr()
        if self.pos != len(self.tokens):
            raise ValueError("invalid expression")
        return result

    def expr(self) -> float:
        value = self.term()
        while self.peek() in ('+', '-'):
            op = self.consume()
            right = self.term()
            if op == '+':
                value += right
            else:
                value -= right
        return value

    def term(self) -> float:
        value = self.factor()
        while self.peek() in ('*', '/'):
            op = self.consume()
            right = self.factor()
            if op == '*':
                value *= right
            else:
                if right == 0:
                    raise ValueError("division by zero")
                value /= right
        return value

    def factor(self) -> float:
        token = self.peek()
        if token is None:
            raise ValueError("invalid expression")
        if token == '(':
            self.consume()
            value = self.expr()
            if self.consume() != ')':
                raise ValueError("invalid expression")
            return value
        elif token == '-':
            self.consume()
            return -self.factor()
        elif isinstance(token, float):
            return self.consume()
        else:
            raise ValueError("invalid expression")


def evaluate(expression: str) -> float:
    tokens = tokenize(expression)
    parser = Parser(tokens)
    return parser.parse()
