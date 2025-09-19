try:
    f = open("file.txt")
    data = f.read()
except FileNotFoundError:
    print("File not found.")
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("This will always run.")
    f.close()
