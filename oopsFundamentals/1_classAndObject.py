class Person:
    def __init__(self, name, age):
        self.name = name  # attribute
        self.age = age    # attribute

    def greet(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

# Creating an object
p1 = Person("Alice", 25)
p1.greet()  # Output: Hi, I'm Alice and I'm 25 years old.
