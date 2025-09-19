from inheritance import Cat, Dog

animals = [Dog("Buddy"), Cat("Whiskers")]

for animal in animals:
    animal.speak()  # Calls the appropriate version based on the object's class
