# Question:
# 1. Import the datetime module.
# 2. Display the current date.
# 3. Display the current date and time.
# 4. Calculate the date after 20 days.
# 5. Calculate the date 10 days ago.
# 6. Display all results with suitable messages.
import datetime
today = datetime.date.today()
current_date = datetime.datetime.now()
future_date = today + datetime.timedelta(days=20)
past_date = today - datetime.timedelta(days=10)
print("todays date",today)
print("current date and time",current_date)
print("future date",future_date)
print("past date", past_date)