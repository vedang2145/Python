# Import the asyncio module.
# Create an asynchronous function named task1().
# Print "Task Started".
# Wait for 2 seconds using asyncio.sleep().
# Print "Task Completed".
# Execute the function using asyncio.run().

import asyncio

async def task1():
    print("Task Started")
    await asyncio.sleep(1)
    print("Task Completed")

asyncio.run(task1())    