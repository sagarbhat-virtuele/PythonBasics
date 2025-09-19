import os
import json
import datetime

# Get the current working directory
print(os.getcwd())

# List files and directories in the current directory
print(os.listdir())

# Convert Python object to JSON
data = {"name": "Alice", "age": 25}
json_data = json.dumps(data)
print(json_data)  # Output: {"name": "Alice", "age": 25}

# Convert JSON back to Python object
data_parsed = json.loads(json_data)
print(data_parsed)  # Output: {'name': 'Alice', 'age': 25}

# Get the current date and time
now = datetime.datetime.now()
print(now)  # Output: current date and time, e.g., 2023-09-16 14:30:00

# Get the current date
current_date = datetime.date.today()
print(current_date)  # Output: 2023-09-16

# Create a specific date
specific_date = datetime.date(2023, 9, 16)
print(specific_date)  # Output: 2023-09-16