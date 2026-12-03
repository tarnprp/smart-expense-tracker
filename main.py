# Variables
username = "Sam"
currency = "THB"
monthly_income = 0
monthly_budget = 0
food_expense = 0.00
transport_expense = 0.00
savings_goal = 0
is_account_active = True

# เปลี่ยน type ของข้อมูล
food_expense = float(food_expense)
transport_expense = float(transport_expense)

print("========================================")
print("         SMART EXPENSE TRACKER")
print("              Version 0.0.1")
print("========================================\n")

print("===== USER PROFILE =====")
print("Username: ", username)
print("Currency: ", currency)
print("Account Active: ", is_account_active, "\n")

print("===== MONTHLY FINANCIAL PROFILE =====")
print(f"Monthly Income: {monthly_income:,.2f} {currency}")
print(f"Monthly Budget: {monthly_budget:,.2f} {currency}")
print(f"Food Expense: {food_expense:,.2f} {currency}")
print(f"Transport Expense: {transport_expense:,.2f} {currency}")
print(f"Savings Goal: {savings_goal:,.2f} {currency}\n")

print("===== DATA TYPE VERIFICATION =====")
print("Username:", type(username))
print("Currency:", type(currency))
print("Monthly Income:", type(monthly_income))
print("Monthly Budget:", type(monthly_budget))
print("Food Expense:", type(food_expense))
print("Transport Expense:", type(transport_expense))
print("Savings Goal:", type(savings_goal))
print("Account Active:", type(is_account_active), "\n")

print("========================================")