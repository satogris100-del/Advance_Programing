#  Basic for loops

for day in range(1, 6):
     print("Day", day, ": Study Python")
     
for number in range(2, 11, 2):
     print(number)
     
daily_saving = 2000
total_saving = 0
for day in range(1, 6):
     total_saving += daily_saving
     print("Day", day, "- Total:", total_saving, "KHR")
     
print("Final savings:", total_saving, "KHR")