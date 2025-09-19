# Regular loop for list creation
squares = []
for i in range(5):
    squares.append(i**2)

print(squares)  # Output: [0, 1, 4, 9, 16]
a = [1, 2, 3, 4, 5]
# List comprehension for the same result
squares_comprehension = [i**2 for i in range(5)]
print(squares_comprehension)  # Output: [0, 1, 4, 9, 16]

# List comprehension with condition
even_squares = [i**2 for i in range(10) if i % 2 == 0]
print(even_squares)  # Output: [0, 4, 16, 36, 64]

ans = [i for i in range(101)]
print(ans)