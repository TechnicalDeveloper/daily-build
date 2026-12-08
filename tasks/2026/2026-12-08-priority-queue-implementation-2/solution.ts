export class PriorityQueue<T> {
    private items: T[] = [];
    private comparator: (a: T, b: T) => number;

    constructor(comparator?: (a: T, b: T) => number) {
        this.comparator = comparator ?? ((a, b) => {
            if (a < b) return -1;
            if (a > b) return 1;
            return 0;
        });
    }

    enqueue(item: T): void {
        this.items.push(item);
        this.bubbleUp(this.items.length - 1);
    }

    dequeue(): T | undefined {
        if (this.isEmpty()) return undefined;
        const root = this.items[0];
        const last = this.items.pop()!;
        if (this.items.length > 0) {
            this.items[0] = last;
            this.sinkDown(0);
        }
        return root;
    }

    peek(): T | undefined {
        return this.items[0];
    }

    size(): number {
        return this.items.length;
    }

    isEmpty(): boolean {
        return this.items.length === 0;
    }

    clear(): void {
        this.items = [];
    }

    private bubbleUp(index: number): void {
        const item = this.items[index];
        while (index > 0) {
            const parentIndex = Math.floor((index - 1) / 2);
            const parent = this.items[parentIndex];
            if (this.comparator(item, parent) >= 0) break;
            this.items[index] = parent;
            index = parentIndex;
        }
        this.items[index] = item;
    }

    private sinkDown(index: number): void {
        const length = this.items.length;
        const item = this.items[index];
        while (true) {
            let leftChildIndex = 2 * index + 1;
            let rightChildIndex = 2 * index + 2;
            let swapIndex = -1;

            if (leftChildIndex < length) {
                const leftChild = this.items[leftChildIndex];
                if (this.comparator(leftChild, item) < 0) {
                    swapIndex = leftChildIndex;
                }
            }

            if (rightChildIndex < length) {
                const rightChild = this.items[rightChildIndex];
                const currentBest = swapIndex === -1 ? item : this.items[swapIndex];
                if (this.comparator(rightChild, currentBest) < 0) {
                    swapIndex = rightChildIndex;
                }
            }

            if (swapIndex === -1) break;
            this.items[index] = this.items[swapIndex];
            index = swapIndex;
        }
        this.items[index] = item;
    }
}
