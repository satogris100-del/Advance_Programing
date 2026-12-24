# Logical operators
age = 20
is_registered = True
meets_age_requirement = age >= 18

is_eligible = is_registered and meets_age_requirement
meets_any_requirement = meets_age_requirement or is_registered
not_registered = not is_registered

print("Is Eligible:", is_eligible)
print("Meets Any Requirement:", meets_any_requirement)
print("Not Registered:", not_registered)
print("Is Registered:", is_registered)