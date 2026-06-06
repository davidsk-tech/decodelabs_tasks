total = 0

print("=== Expense Tracker ===")
print("Type 'done' to see your total.\n")

while True:
    entry = input("Enter expense amount: ").strip()

    if entry.lower() == "done":
        print(f"\n💰 Total Spent: ${total:.2f}")
        break

    try:
        expense = float(entry)
        total += expense
        print(f"✅ Added. Running total: ${total:.2f}")
    except ValueError:
        print("⚠️ Invalid input. Enter a number only.")