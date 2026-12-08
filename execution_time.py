
# Practice 1: Asynchronous execution
# Create three asynchronous tasks using asyncio.
# Task 1: sleep for 4 seconds
# Task 2: sleep for 2 seconds
# Task 3: sleep for 3 seconds
# Execute all three tasks concurrently using asyncio.gather().
import asyncio
async def task1():
   print("Task1 started")
   await asyncio.sleep(4)
   print("Task1 completed")

async def task2():
   print("Task2 started")
   await asyncio.sleep(2)
   print("Task2 completed")

async def task3():
   print("Task3 started")
   await asyncio.sleep(3)
   print("Task3 completed")
   
async def main():
   await asyncio.gather(task1(),task2(),task3())
asyncio.run(main())
   
  

