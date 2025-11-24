from collections import deque

# Create queue
queue = deque()

# Append items to the queue
queue.append(1)
queue.append(2)
queue.append(3)
queue.append(4)
queue.append(5)

# See the queue
print(queue)

# Remove element from the front
x = queue.popleft()
print(x)  # 1
print(queue)

# Remove element from the back
y = queue.pop()
print(y)  # 5
print(queue)
