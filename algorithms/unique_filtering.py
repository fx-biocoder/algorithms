items = [
    "apple",
    "banana",
    "orange",
    "pear",
    "apple",
    "banana",
    "orange",
    "orange",
    "banana",
    "pear"
]

unique_items = set()

for item in items:
    unique_items.add(item)

print(unique_items)

# Or even simpler:
unique_fruits = set(items)
print(unique_fruits)

sentence = "The quick brown fox jumps over the lazy dog."

unique_letters = {c for c in sentence.lower() if c.isalnum()}
print(unique_letters)
