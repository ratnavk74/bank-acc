import sys

if len(sys.argv) == 3:
    initial_balance = float(sys.argv[1])
    deposit_amount = float(sys.argv[2])
    print("User provided values:")
else:
    initial_balance = 1000.0      # default balance
    deposit_amount = 500.0        # default deposit
    print("No input provided — using default values:")

updated_balance = initial_balance + deposit_amount

print("\n----- BANK ACCOUNT BALANCE -----")
print("Initial Balance:", initial_balance)
print("Deposit Amount:", deposit_amount)
print("Updated Balance:", updated_balance)
