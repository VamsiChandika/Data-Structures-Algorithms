from collections import deque

dq = deque()

# Insert at rear side
dq.append(10)
dq.append(20)

# Insert at front
dq.appendleft(5)

# pop() - delete from rear side
dq.pop()

# popleft() - delete from front side
dq.popleft()

print(dq)



