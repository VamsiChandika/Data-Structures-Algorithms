'''class CicularQueue:
    def __init__(self,size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def enqueue(self,data):
        if (self.rear + 1) % self.size == self.front:
            print("OverFlow")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size # indexes - 0, 1, 2
        self.queue[self.rear] = data

    def dequeue(self):
        if self.front == -1:
            print("Underflow")
            return

        data = self.queue[self.front]

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        return data
    
    def display(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        i = self.front
        while True:
            print(self.queue[i],end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size # indexes - 0, 1, 2
        print()

cq = CicularQueue(3)

cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)

cq.dequeue()

cq.display()'''


class Circule:
    def __init__(self,size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rare = -1

    def enqueue(self,data):
        if (self.rare + 1) % self.size == self.front:
            print("OverFlow")
            return

        if self.front == -1:
            self.front = 0

        self.rare = (self.rare + 1) % self.size
        self.queue[self.rare] = data

    def dequeue(self):
        if self.front == -1:
            print("Underflow")
            return

        data = self.queue[self.front]

        if self.front == self.rare:
            self.front = self.rare = -1
        else:
            self.front = (self.front + 1) % self.size

        return data

    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return
        
        i = self.front
        while True:
            print(self.queue[i],end=" ")
            if i == self.rare:
                break
            i = (i + 1) % self.size
        print()


c = Circule(2)

c.enqueue(10)
c.enqueue(20)

c.dequeue()

c.display()


