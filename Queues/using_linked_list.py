'''class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self,data):
        new_node = node(data)

        if not self.rear:
            self.front = self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if not self.front:
            print("Underflow")
            return
        
        temp = self.front
        self.front = self.front.next

        if not self.front:
            self.rear = None
            
        return temp.data


    def display(self):
        temp = self.front
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("Null")


q = queue()

q.enqueue(100)
q.enqueue(20)
q.enqueue(30)

print(q.dequeue())

q.display()'''


class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self,data):
        new_node = node(data)

        if not self.rear:
            self.front = self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if not self.rear:
            print("Underflow")
            return

        temp = self.front
        self.front = self.rear.next

        if not self.front:
            self.rear = None
        return temp.data

    def display(self):
        temp = self.front
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("Null")


q = queue()

q.enqueue(10)

q.dequeue()

q.display()









































