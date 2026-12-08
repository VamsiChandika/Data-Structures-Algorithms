'''class Chain:
    def __init__(self,size):
        self.size = size
        self.hash_table = [[] for _ in range(size)]

    def insert(self,key):
        index = key % self.size
        self.hash_table[index].append(key)
        return

    def display(self):
        print(self.hash_table)

    def search(self,key):
        index = key % self.size
        return key in self.hash_table[index]

    def delete(self,key):
        index = key % self.size
        if key in self.hash_table[index]:
            self.hash_table[index].remove(key) 

c = Chain(5)

c.insert(10)
c.insert(20)
c.insert(13)
c.insert(19)

c.display()

print(c.search(20))

c.delete(20)
c.display()'''

# With Duplicates
'''class Chain:
    def __init__(self,size):
        self.size = size
        self.hash_table = [[] for _ in range(size)]

    def insert(self,key):
        index = key % self.size
        if key in self.hash_table[index]:
            self.hash_table[index].append(f"Duplicate {key}")
        else:
            self.hash_table[index].append(key)

    def display(self):
        print(self.hash_table)

c = Chain(5)

c.insert(10)
c.insert(20)
c.insert(30)
c.insert(20)
c.insert(50)
c.insert(20)
c.insert(13)
c.insert(19)

c.display()'''



'''size = 10
table = [[] for _ in range(size)]

def insert(key):
    index = key % size
    table[index].append(key)

def delete(key):
    index = key % size

    if  key in table[index]:
        table[index].remove(key)

def search(key):
    index = key % size
    if key in table[index]:
        return True
    return False

insert(10)
insert(20)
insert(15)
insert(25)

delete(15)

print(search(20))

print(table)'''

