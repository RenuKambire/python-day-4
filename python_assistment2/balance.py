# Question:
# Create a withdrawal program.
# Reject invalid amounts and handle exceptions.
# Display a completion message.

balance = 10000

try:
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise Exception("Insufficient balance")

    balance -= amount

except ValueError as e:
    print(e)

except Exception as e:
    print(e)

else:
    print("Withdrawal successful")
    print("Remaining balance:", balance)

finally:
    print("Thank you")