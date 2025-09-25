import csv

# Function to load dataset from CSV
def load_dataset(filename):
    data = []
    with open(filename, "r") as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        for row in reader:
            if len(row) < 2:  
                print(f"⚠️ Skipping bad row: {row}")
                continue
            data.append((row[0], row[1]))
    return data

# Recursive Binary Search with exception handling
def binary_search_recursion(data, key, low, high):
    try:
        if low > high:
            raise ValueError(f"❌ Key '{key}' not found in data")
        
        mid = (low + high) // 2
        
        if data[mid][0] == key:
            return data[mid]
        elif key < data[mid][0]:
            return binary_search_recursion(data, key, low, mid - 1)
        else:
            return binary_search_recursion(data, key, mid + 1, high)
    
    except Exception as e:
        return str(e)

# Load dataset
data = load_dataset("dataset.csv")

# Sort numerically by key number
data.sort(key=lambda x: int(x[0][1:]))

# Take user input
user_input = input("Enter the key to search (e.g., k500 or 500): ").strip()

# Normalize input
if user_input.isdigit():        # if user enters just a number like "55"
    search_key = "k" + user_input
else:
    search_key = user_input

# Perform binary search
result = binary_search_recursion(data, search_key, 0, len(data)-1)
print("🔎 Search Result:", result)
