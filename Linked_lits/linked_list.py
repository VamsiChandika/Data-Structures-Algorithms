'''# Traversal
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None   #[Data,Next]

# Create list manually
head = Node(10) # 1st node [10|None]  --> [10|1000] -> [20|2000]
head.next = Node(20) # 2nd node [20|None] --> 1000
head.next.next = Node(30) # 3rd node [30|None] --> 2000

# Traversal
temp = head
while temp:
    print(temp.data,end=" -> ")
    temp = temp.next
print("Null")'''


'''# Insertion at beginning
class node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = node(20)
head.next = node(30)

new_node = node(10)
new_node.next = head  # Inserting at beginning
head = new_node # So now head is new_node

temp = head
while temp:
    print(temp.data,end=" -> ")
    temp = temp.next
print("Null")'''

'''# Insertion at end
class node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = node(10)
head.next = node(20)
head.next.next = node(30)

new_node = node(40)

temp = head
while temp.next.next:
    temp = temp.next

temp.next.next = new_node # Insertion at end

temp = head
while temp:
    print(temp.data,end=" -> ")
    temp = temp.next
print("Null")'''


# Deletion
'''class node:
    def __init__(self,data):
        self.data = data
        self.next = None

head = node(10)
head.next = node(20)
head.next.next = node(30)


key = 20 # Delete 20
temp = head
prev = None

while temp and temp.data != key :
     prev = temp # 10
     temp = temp.next # 20

if temp == head:
    head = head.next
elif temp:
    prev.next = temp.next

# Print
temp = head 
while temp:
     print(temp.data,end=" -> ")
     temp = temp.next
print("Null")'''

'''class node:
    def __init__(self,data):
        self.data = data
        self.next= None

head = node(10)
head.next = node(20)
head.next.next = node(30)

start_node = node(5) # Insertion at start 
 
start_node.next = head 
head = start_node

head.next.next.next = node(40)

end_node = node(50) # Insertion at end

temp = head.next.next
temp.next.next = end_node

key = 10   # Deletion by key
temp = head
prev = None

while temp and temp.data != key:
     prev = temp
     temp = temp.next

if temp == head:
    head = head.next
elif temp:
    prev.next = temp.next   

temp = head
while temp:
    print(temp.data,end=" -> ")
    temp = temp.next
print("Null")'''







