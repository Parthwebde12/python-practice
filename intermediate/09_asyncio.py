"""09 - Asyncio & async/await (best for I/O-bound work like APIs and DBs)."""

import asyncio
import time


async def fetch(name, delay):
    """Simulate a slow network/API call without blocking other tasks."""
    print(f"  Start {name} ({delay}s)")
    await asyncio.sleep(delay)
    print(f"  Done  {name}")
    return f"data-{name}"


async def main():
    start = time.perf_counter()

    # Run all 3 concurrently: total time is ~1s instead of 3s
    results = await asyncio.gather(
        fetch("users", 1),
        fetch("orders", 1),
        fetch("payments", 1),
    )

    elapsed = time.perf_counter() - start
    print(f"\nResults: {results}")
    print(f"Total time: ~{elapsed:.1f}s (sequential would be ~3.0s)")


if __name__ == "__main__":
    asyncio.run(main())
