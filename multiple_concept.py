
# Practice 3: Student Marks Processing
# Store student names and marks in a dictionary.
# Use an asynchronous function to process the records.
# Use asyncio.sleep() to simulate processing time.
# Use filter() to select students scoring more than 60.
# Display their names and marks.
# Execute using asyncio.run().
import asyncio
students = {
  "Riya" : 60,
  "Renu" : 70,
  "amit" : 65,
  "mukta" : 80}
async def process():
  print("processing the records")
  await asyncio.sleep(2)
  result = filter(lambda item:item[1] > 60,students.items())
  print(list(result))
asyncio.run(process())        
  
