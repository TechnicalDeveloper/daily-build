export interface RetryOptions {
  retries: number;
  baseDelay?: number;
  maxDelay?: number;
  backoffFactor?: number;
  shouldRetry?: (error: unknown, attempt: number) => boolean;
}

export async function withRetry<T>(fn: () => Promise<T>, options: RetryOptions): Promise<T> {
  const {
    retries,
    baseDelay = 1000,
    maxDelay = Infinity,
    backoffFactor = 2,
    shouldRetry = () => true,
  } = options;

  if (retries < 0) {
    throw new Error("retries must be non-negative");
  }

  let attempt = 0;

  while (true) {
    try {
      return await fn();
    } catch (error) {
      if (attempt >= retries || !shouldRetry(error, attempt)) {
        throw error;
      }
      const delay = Math.min(baseDelay * Math.pow(backoffFactor, attempt), maxDelay);
      await new Promise((resolve) => setTimeout(resolve, delay));
      attempt++;
    }
  }
}
