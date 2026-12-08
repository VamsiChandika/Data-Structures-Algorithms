'''class node:
    def __init__(self,data):
        self.data= data
        self.next = None  

class stack:
    def __init__(self):
        self.top = None

    def push(self,data):
        new_node = node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if not self.top:
            print("Stack Underflow")
            return
        temp = self.top
        self.top = self.top.next
        return temp.data

    def is_empty(self):
        if not self.top:
            print("Stack is empty")
            return

    def display(self):
        temp = self.top
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("Null")

st = stack()

st.pop()

st.is_empty()

st.display()'''


class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class stack:
    def __init__(self):
        self.top = None

    def push(self,data):
        new_node = node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if not self.top:
            print("Underflow")
            return
        temp = self.top
        self.top = self.top.next
        return temp.data
        
    def display(self):
        temp = self.top
        while temp:
            print(temp.data,end=" -> ")
            temp = temp.next
        print("Null")

s = stack()

s.push(10)
s.push(20)
s.push(30)

s.pop()

s.display()

        










