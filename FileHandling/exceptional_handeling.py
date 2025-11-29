a = 5
b = 0

try:
    print("The result is ",a/b)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except Exception as e:
    print("An unexpected error occurred:", e)
finally:
    print("Execution completed.")

print("Program continues...")