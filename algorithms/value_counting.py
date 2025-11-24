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

counter = dict()

for item in items:
    if item in counter.keys():
        counter[item] += 1
    else:
        counter[item] = 1

print(counter)
