print("<=========Daily Expense Mapper=========>")
expending_by_category = {}
month_expending = 30

for day in range(1, month_expending + 1):
     print(f"\n--- Day {day} ---")
     while True:
          category = input("Category (e.g., food, transport, bills) or 'done' for today: ").strip.lower()
          if category == "done":
               break
          amount = float(input(f"Amount spend on {category}: "))
     