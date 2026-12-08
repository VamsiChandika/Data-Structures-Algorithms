import heapq

pq = []

# Inserting
heapq.heappush(pq,40)  
heapq.heappush(pq,30)
heapq.heappush(pq,10)  
heapq.heappush(pq,20)

# Root value is less than child value
# So we used heapq 
# then the values print the small root node first 
# if it is less than child node

print("priority", pq)  

# Remove highest priority (smallest)
print("Removed", heapq.heappop(pq))  # Removes smallest element

print(pq) # printed ascending order