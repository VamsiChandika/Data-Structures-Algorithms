'''class stack:
    def __init__(self,capacity):
        self.stack = []
        self.capacity = capacity

    def push(self,data):
        if len(self.stack) == self.capacity:
            print("Stack Overflow")
            return
        self.stack.append(data)

    def pop(self):
        if not self.stack:
            print("Stack Underflow")
            return
        self.stack.pop()

    def display(self):
         print(self.stack)

s = stack(3)

s.push(10)
s.push(20)
s.push(30)
s.pop()

s.display()'''
    

class stack:
    def __init__(self,capacity):
            self.capacity = capacity
            self.stack = []
    
    def push(self,data):
        if len(self.stack) == self.capacity:
            print("Overflow")
            return
        self.stack.append(data)

    def pop(self):
        if not self.stack:
            print("Underflow")
            return
        self.stack.pop()

    def display(self):
        print(self.stack)

s = stack(3)


s.pop()

s.display()





























