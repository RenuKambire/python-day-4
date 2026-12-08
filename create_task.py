
# Practice 2: asyncio.create_task()
# Create an asynchronous function called download().
# Print "Download started".
# Wait for 3 seconds using asyncio.sleep().
# Print "Download completed".
# In main(), schedule download() using asyncio.create_task().
# Print "Checking other files".
# Await the task to finish.
# Run main() using asyncio.run().
import asyncio
async def download():
  print("Download started")
  await asyncio.sleep(3)
  print("Download completed")
  
async def main():
  d1 = asyncio.create_task(download())
  print("Checking other files")
  await d1
asyncio.run(main())  
  
  
