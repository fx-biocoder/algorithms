# Create dictionary
items1 = dict({"key1": 1, "key2": 2, "key3": 3, "key4": 4})
print(items1)

# Create hash map progressively
items2 = dict()
items2["key1"] = 5
items2["key2"] = 6
items2["key3"] = 7
items2["key4"] = 8
print(items2)

# Replace item
items2["key2"] = "six"
print(items2)

# Access non-existent key
try:
    print(items2["key5"])
except KeyError:
    print("KeyError")

# Iterate keys and values in the hash map
for key, value in items2.items():
    print(f"{key}: {value}")
