export function evaluate(expression: string): number {
    let pos = 0;
    const input = expression;

    const skipWhitespace = () => {
        while (pos < input.length && /\s/.test(input[pos])) pos++;
    };

    const parseNumber = (): number => {
        skipWhitespace();
        const start = pos;
        while (pos < input.length && /\d/.test(input[pos])) pos++;
        if (pos < input.length && input[pos] === '.') {
            pos++;
            while (pos < input.length && /\d/.test(input[pos])) pos++;
        }
        if (start === pos) throw new Error('Expected number');
        const numStr = input.slice(start, pos);
        const num = Number(numStr);
        if (isNaN(num)) throw new Error('Invalid number');
        return num;
    };

    const parseFactor = (): number => {
        skipWhitespace();
        if (pos >= input.length) throw new Error('Unexpected end of input');
        if (input[pos] === '-') {
            pos++;
            return -parseFactor();
        }
        if (input[pos] === '(') {
            pos++;
            const val = parseExpression();
            skipWhitespace();
            if (pos >= input.length || input[pos] !== ')') throw new Error('Expected closing parenthesis');
            pos++;
            return val;
        }
        return parseNumber();
    };

    const parseTerm = (): number => {
        let value = parseFactor();
        while (true) {
            skipWhitespace();
            if (pos >= input.length) break;
            if (input[pos] === '*') {
                pos++;
                value *= parseFactor();
            } else if (input[pos] === '/') {
                pos++;
                const divisor = parseFactor();
                if (divisor === 0) throw new Error('Division by zero');
                value /= divisor;
            } else {
                break;
            }
        }
        return value;
    };

    const parseExpression = (): number => {
        let value = parseTerm();
        while (true) {
            skipWhitespace();
            if (pos >= input.length) break;
            if (input[pos] === '+') {
                pos++;
                value += parseTerm();
            } else if (input[pos] === '-') {
                pos++;
                value -= parseTerm();
            } else {
                break;
            }
        }
        return value;
    };

    const result = parseExpression();
    skipWhitespace();
    if (pos !== input.length) throw new Error('Unexpected characters in expression');
    return result;
}
