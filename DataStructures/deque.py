from collections import deque

queue = deque()

queue.append("A")
queue.append("B")
queue.append("C")

x = queue.popleft()

queue.append("D")

y = queue.popleft()