def describe_person(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")
    print()

print()
# Using keyword arguments
describe_person(age=30, name="Bob", city="New York")
# Output: Bob is 30 years old and lives in New York.
