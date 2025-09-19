# Lambda function to add two numbers
add = lambda x, y: x + y

print(add(5, 3))  # Output: 8

# Lambda function in a map() operation
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16]
