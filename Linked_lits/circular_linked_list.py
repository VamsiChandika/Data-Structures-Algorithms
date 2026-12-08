'''class cnode:
    def __init__(self,data):
        self.data = data
        self.next = None

class cll:
    def __init__(self):
        self.head = None

    def insert_end(self,data):
        new_node = cnode(data)

        if not self.head:
            self.head = new_node
            new_node.next = self.head # Circular list
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    def display(self):
        if self.head == None:
           print("NO NODES YET")
           return
        
        else:
            temp = self.head 
            while True:
                print(temp.data,end=" -> ")
                temp = temp.next
                if temp == self.head:
                    break
            print("Back to head")   
        
cl = cll()
cl.insert_end(10)
cl.insert_end(20)
cl.insert_end(30)

cl.display()'''


class cnode:
    def __init__(self,data):
        self.data = data
        self.next = None

class circularlinkedlist:
    def __init__(self):
        self.head = None

    def insert_end(self,data):
        new_node = cnode(data)

        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    def display(self):
        if not self.head:
            print("No Nodes Yet")
        else:
            temp = self.head
            while True:
                print(temp.data,end=" -> ")
                temp = temp.next
                if temp == self.head:
                   break
            print("Back to Head node")

cl = circularlinkedlist()

cl.insert_end(10)
cl.insert_end(20)
cl.insert_end(30)
cl.insert_end(40)

cl.display()

