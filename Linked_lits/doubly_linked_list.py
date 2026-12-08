'''class dnode:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class dbll:
    def __init__(self):
        self.head = None

    def insert_end(self,data):
        new_node = dnode(data)

        if not self.head:
            self.head = new_node
            return

        temp = self.head # head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def display(self):
        temp = self.head
        while temp:
            print(temp.data,end=" <-> ")
            temp = temp.next
        print("Null")

dll = dbll()
dll.insert_end(10)
dll.insert_end(20)
dll.insert_end(30)

dll.display()'''



class dnode:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None

class doublelinkedlist:
    def __init__(self):
        self.head = None 
     
    def insert_end(self,data):
        new_node = dnode(data)

        if not self.head:
            self.head = new_node
            return  

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def display(self):
        temp = self.head
        while temp:
            print(temp.data,end=" <-> ")
            temp = temp.next
        print("Null")

dll = doublelinkedlist()

dll.insert_end(10)
dll.insert_end(20)
dll.insert_end(30)
dll.insert_end(40)

dll.display()




















