interface Token {
  type: 'Number' | 'Plus' | 'Minus' | 'Star' | 'Slash' | 'LParen' | 'RParen';
  value?: number;
}

function tokenize(input: string): Token[] {
  const tokens: Token[] = [];
  let i = 0;
  const isDigit = (ch: string) => ch >= '0' && ch <= '9';
  while (i < input.length) {
    const ch = input[i];
    if (ch === ' ' || ch === '\t' || ch === '\n') {
      i++;
      continue;
    }
    if (isDigit(ch) || (ch === '.' && i + 1 < input.length && isDigit(input[i + 1]))) {
      let numStr = '';
      while (i < input.length && (isDigit(input[i]) || input[i] === '.')) {
        numStr += input[i];
        i++;
      }
      const num = Number(numStr);
      if (Number.isNaN(num)) {
        throw new Error(`Invalid number: ${numStr}`);
      }
      tokens.push({ type: 'Number', value: num });
    } else if (ch === '+') {
      tokens.push({ type: 'Plus' });
      i++;
    } else if (ch === '-') {
      tokens.push({ type: 'Minus' });
      i++;
    } else if (ch === '*') {
      tokens.push({ type: 'Star' });
      i++;
    } else if (ch === '/') {
      tokens.push({ type: 'Slash' });
      i++;
    } else if (ch === '(') {
      tokens.push({ type: 'LParen' });
      i++;
    } else if (ch === ')') {
      tokens.push({ type: 'RParen' });
      i++;
    } else {
      throw new Error(`Unexpected character: ${ch}`);
    }
  }
  return tokens;
}

export function evaluateExpression(expr: string): number {
  const tokens = tokenize(expr);
  if (tokens.length === 0) {
    throw new Error('Empty expression');
  }

  let pos = 0;

  function peek(): Token {
    return tokens[pos];
  }

  function consume(): Token {
    if (pos >= tokens.length) {
      throw new Error('Unexpected token');
    }
    return tokens[pos++];
  }

  function parseExpression(): number {
    let left = parseTerm();
    while (pos < tokens.length && (peek().type === 'Plus' || peek().type === 'Minus')) {
      const op = consume();
      const right = parseTerm();
      left = op.type === 'Plus' ? left + right : left - right;
    }
    return left;
  }

  function parseTerm(): number {
    let left = parseFactor();
    while (pos < tokens.length && (peek().type === 'Star' || peek().type === 'Slash')) {
      const op = consume();
      const right = parseFactor();
      if (op.type === 'Star') {
        left = left * right;
      } else {
        if (right === 0) {
          throw new Error('Division by zero');
        }
        left = left / right;
      }
    }
    return left;
  }

  function parseFactor(): number {
    if (pos < tokens.length && peek().type === 'Minus') {
      consume();
      return -parseFactor();
    }
    const token = consume();
    if (token.type === 'Number') {
      return token.value!;
    }
    if (token.type === 'LParen') {
      const val = parseExpression();
      const close = consume();
      if (close.type !== 'RParen') {
        throw new Error('Expected )');
      }
      return val;
    }
    throw new Error('Unexpected token');
  }

  const result = parseExpression();
  if (pos !== tokens.length) {
    throw new Error('Unexpected trailing tokens');
  }
  return result;
}
