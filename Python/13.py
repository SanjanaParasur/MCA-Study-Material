import asyncio

async def task1():
    print("Task 1 Started")
    await asyncio.sleep(5)
    print("Task 1 Complete")
    return "Task1"

async def task2():
    print("Task 2 Started")
    await asyncio.sleep(2)
    print("Task 2 Complete")
    return "Task2"

async def main():
    result = await asyncio.gather(
        task1(),
        task2()
    )
    print(result)

asyncio.run(main())