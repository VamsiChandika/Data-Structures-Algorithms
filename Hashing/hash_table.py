'''# Using list
class Hash:
    def __init__(self,size):
        self.size = 10
        self.hash_table = [None] * size

    def insert(self,key):
        index = key % self.size
        self.hash_table[index] = key

    def display(self):
        print(self.hash_table)

h = Hash(10)

h.insert(27)
h.insert(35)
h.insert(42)
h.insert(62)
h.insert(80)

h.display()'''


size = 5
table = [None] * size
def insert(key):
    index = key % size
    table[index] = key

def delete(key):
    index = key % size
    if table[index] == key:
        table[index] =  None
    
insert(10)
insert(26)
insert(37)

delete(26)

print(table)

