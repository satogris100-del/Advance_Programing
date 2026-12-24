
print("Hello, Bab Phen!")

name = input("What is your name? ")
age = int(input("How old are you: "))

print(f"Nice to meet you, {name}!")
print(f"You are: {age} years old.")

if age < 18:
     print("You are a minor.")

elif age >=  18 and age <= 20:
     print("You are a young adult.")
elif age >= 21 and age <= 64: 
     print("You are older!.")