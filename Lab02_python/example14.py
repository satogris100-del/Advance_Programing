
# While loops and input validation

amount = int(input("Enter top-up amount (KHR): "))
while amount <= 0:
     print("Invalid amount.")
     amount = int(input("Enter top-up amount again: "))
print("Accepted:", amount, "KHR")

for locker in range(1, 6):
     if locker == 4:
          print("Locker found!")
          break
     print("Checking locker:", locker)
     
for seat in range(1, 6):
     if seat == 3:
          continue
     print("Available seat:", seat)
     
# Nested loops
for row in range(1, 3):
     for seat in range(1, 4):
          print("Row:", row, "Seat:", seat)