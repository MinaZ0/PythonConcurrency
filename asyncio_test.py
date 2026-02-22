import asyncio

async def say_hello(name, delay):
    await asyncio.sleep(delay)
    print(f"Hello, {name} after {delay} seconds")

async def main():
    await asyncio.gather(
        say_hello("User1", 1),
        say_hello("User2", 2)
    )

asyncio.run(main())