age = input("what is your current age?")
day = (65 - int(age)) * 365
week = int(day/7)
month = int(day/30)
a = int(age) * 365
b = int(a/7)
c = int(a/30)
print("if your final age is 65 then:")
print(f"You have {day} days, {week} weeks, and, {month} months left")
print(f"You have {a} days, {b} weeks, and,    {c} months passed")
