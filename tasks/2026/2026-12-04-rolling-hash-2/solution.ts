function mulMod(a: number, b: number, mod: number): number {
    return Number((BigInt(a) * BigInt(b)) % BigInt(mod));
}

function modPow(a: number, b: number, mod: number): number {
    let result = 1n;
    let base = BigInt(a) % BigInt(mod);
    let exp = BigInt(b);
    let m = BigInt(mod);
    while (exp > 0n) {
        if (exp & 1n) result = (result * base) % m;
        base = (base * base) % m;
        exp >>= 1n;
    }
    return Number(result);
}

export class RollingHash {
    private base: number;
    private mod: number;
    private invBase: number;
    private chars: number[] = [];
    private head = 0;
    private hashVal = 0;
    private powBase = 1;
    private sz = 0;

    constructor(base = 131, mod = 1000000007) {
        this.base = base % mod;
        this.mod = mod;
        this.invBase = modPow(this.base, mod - 2, mod);
    }

    push(char: string): void {
        const code = char.charCodeAt(0);
        this.chars.push(code);
        if (this.sz === 0) {
            this.hashVal = code % this.mod;
            this.powBase = 1;
        } else {
            this.hashVal = mulMod(this.hashVal, this.base, this.mod) + code;
            this.hashVal %= this.mod;
            this.powBase = mulMod(this.powBase, this.base, this.mod);
        }
        this.sz++;
    }

    shift(): void {
        if (this.sz === 0) {
            throw new Error('Cannot shift from an empty rolling hash');
        }
        const left = this.chars[this.head];
        const term = mulMod(left, this.powBase, this.mod);
        this.hashVal = (this.hashVal - term) % this.mod;
        if (this.hashVal < 0) this.hashVal += this.mod;
        this.head++;
        this.sz--;
        if (this.sz > 0) {
            this.powBase = mulMod(this.powBase, this.invBase, this.mod);
        } else {
            this.powBase = 1;
        }
    }

    getHash(): number {
        return this.hashVal;
    }

    size(): number {
        return this.sz;
    }
}
