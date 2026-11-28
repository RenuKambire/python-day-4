# Question:
# Create an asynchronous function named student().
# Print the first message.
# Wait for 3 seconds.
# Print the second message.
# Execute using asyncio.run().
import asyncio
async def student():
  print("student is studying Python")
  await asyncio.sleep(3)
  print("Student completed Python practice")
asyncio.run(student()) 