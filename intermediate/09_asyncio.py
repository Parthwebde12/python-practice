"""09 - Asyncio & async/await (great for waiting on APIs or DBs)."""

import asyncio


async def fetch(name, delay):
    print(f"Start {name}")
    await asyncio.sleep(delay)
    print(f"Done  {name}")
    return f"data-{name}"


async def main():
    # Runs both at the same time (~1s total, not 2s)
    results = await asyncio.gather(
        fetch("users", 1),
        fetch("orders", 1),
    )
    print("Results:", results)


if __name__ == "__main__":
    asyncio.run(main())
