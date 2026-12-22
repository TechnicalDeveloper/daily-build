import re

def evaluate(expr: str) -> float:
    tokens = tokenize(expr)
    parser = Parser(tokens)
    result = parser.parse()
    if parser.current_token[0] != 'EOF':
        raise ValueError("Unexpected token")
    return result

def tokenize(s):
    tokens = []
    i = 0
    while i < len(s):
        if s[i].isspace():
            i += 1
            continue
        if s[i].isdigit():
            start = i
            while i < len(s) and (s[i].isdigit() or s[i] == '.'):
                i += 1
            num_str = s[start:i]
            try:
                val = float(num_str)
            except ValueError:
                raise ValueError(f"Invalid number: {num_str}")
            tokens.append(('NUMBER', val))
        elif s[i] in '+-*/()':
            tokens.append((s[i], s[i]))
            i += 1
        else:
            raise ValueError(f"Invalid character: {s[i]}")
    tokens.append(('EOF', None))
    return tokens

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = tokens[0]

    def advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current_token = self.tokens[self.pos]
        else:
            self.current_token = ('EOF', None)

    def eat(self, token_type):
        if self.current_token[0] == token_type:
            self.advance()
        else:
            raise ValueError(f"Expected {token_type}, got {self.current_token}")

    def parse(self):
        return self.expr()

    def expr(self):
        node = self.term()
        while self.current_token[0] in ('+', '-'):
            op = self.current_token[0]
            self.eat(op)
            right = self.term()
            if op == '+':
                node = node + right
            else:
                node = node - right
        return node

    def term(self):
        node = self.factor()
        while self.current_token[0] in ('*', '/'):
            op = self.current_token[0]
            self.eat(op)
            right = self.factor()
            if op == '*':
                node = node * right
            else:
                if right == 0:
                    raise ZeroDivisionError("division by zero")
                node = node / right
        return node

    def factor(self):
        if self.current_token[0] == 'NUMBER':
            val = self.current_token[1]
            self.eat('NUMBER')
            return val
        elif self.current_token[0] == '(':
            self.eat('(')
            result = self.expr()
            self.eat(')')
            return result
        elif self.current_token[0] == '-':
            self.eat('-')
            return -self.factor()
        else:
            raise ValueError(f"Unexpected token: {self.current_token}")
