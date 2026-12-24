item = [
     1,2,3,4,90, 80,22,11,7,9,6
]
even = []
odd = []
for items in item:
     if items % 2 == 0:
          even.append(items)
     else:
          odd.append(items)

# even = [items for items in item if items % 2 == 0]
# odd = [items for items in item if items % 2 != 0]
          
print(f"Even Numbers: {even}")
print(f"Odd Numbers: {odd}")