export class RollingHash {
  private readonly s: string;
  private readonly base: bigint = 131n;
  private readonly mod: bigint = 1000000007n;
  private readonly prefixHash: bigint[];
  private readonly pow: bigint[];

  constructor(s: string) {
    this.s = s;
    const n = s.length;
    this.prefixHash = new Array<bigint>(n + 1).fill(0n);
    this.pow = new Array<bigint>(n + 1).fill(1n);

    for (let i = 0; i < n; i++) {
      const charCode = BigInt(s.charCodeAt(i));
      this.prefixHash[i + 1] = (this.prefixHash[i] * this.base + charCode) % this.mod;
      this.pow[i + 1] = (this.pow[i] * this.base) % this.mod;
    }
  }

  hash(start: number, length: number): number {
    if (start < 0 || length < 0 || start + length > this.s.length) {
      throw new Error("Invalid substring range");
    }
    if (length === 0) return 0;

    const result =
      (this.prefixHash[start + length] -
        (this.prefixHash[start] * this.pow[length]) % this.mod +
        this.mod) %
      this.mod;
    return Number(result);
  }
}
