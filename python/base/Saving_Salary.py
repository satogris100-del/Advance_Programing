print("<=========Let Analyze about Salary========>")

total_saved = 0.0
for month in range(1, 13):
     salary = float(input(f"Input the salary to saving in Month {month} $:"))

     total_saved += salary
     


print("<===================================================>")
print(f"Total saved money in 12 month a year: {total_saved}$")
print("<===================================================>")
