print("Welcome to the tip calculator.")
k = float(input("What was the total bill? $"))
m = float(input("What percentage tip would you like to give? 10, 12, or 15? "))
n = float(input("How many people to spilt the bill? "))
z = (m/100) + 1
result = round((k / n) * z, 2)
final_result = "{:.2f}".format(result)
print(f"Each person should pay: ${final_result}")
