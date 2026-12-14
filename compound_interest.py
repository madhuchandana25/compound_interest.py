# compound_interest.py
print("25331A05P0 || Compound interest output")
print("===== COMPOUND INTEREST CALCULATOR =====")
name = input("Enter your name: ")
p = float(input("Enter the principal amount: "))
r = float(input("Enter the rate of interest (%): "))
t = float(input("Enter the time period (in years): "))

print("\nCalculation Details")
print("Name:", name)
print("Principal:", p)
print("Rate:", r, "%")
print("Time:", t, "years")

choice = input("\nDo you want to calculate? (yes/no): ")
if choice.lower() == "yes":
    if p > 0 and r >= 0 and t > 0:
        amount = p * (1 + r / 100) ** t
        ci = amount - p

        print("\n===== INTEREST REPORT =====")
        print("Principal Amount:", p)
        print("Compound Interest:", round(ci, 2))
        print("Total Amount:", round(amount, 2))
    else:
        print("Please enter valid values!")
else:
    print("Calculation cancelled!")

