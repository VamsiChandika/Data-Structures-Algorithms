'''class LInearProb:
    def __init__(self,size):
        self.size = size
        self.hash_table = [None] * size

    def insert(self,key):
        index = key % self.size

        while self.hash_table[index] is not None:
            index = (index + 1) % self.size

        self.hash_table[index] = key

    def search(self,key):
        index = key % self.size
        start = index

        while self.hash_table[index] is not None:
            if self.hash_table[index] == key:
                return True

            index = (index + 1) % self.size

            if index == start:
                break

        return False

    def delete(self,key):
        index = key % self.size 
        start = index 
        while self.hash_table[index] is not None:
            if key == self.hash_table[index]:
                self.hash_table.pop(index)
                return
            index = (index + 1) % self.size

            if index == start:
                break
     
        print(f"{key} not available")    
        return

    def display(self):
        print(self.hash_table)

l = LInearProb(5)

l.insert(10)
l.insert(20)
l.insert(30)
l.insert(40)

print(l.search(40))

l.display()

l.delete(50)

l.display()'''



'''size = 10
table = [None] * size

def insert(*key):
    for key in key:
        index = key % size
        start = index

        while table[index] is not None:
            index = (index + 1) % size

        table[index] = key

def delete(*key):
    for key in key:
        index = key % size

        while table[index] is not None:
            if table[index] == key:
                table[index] = "Deleted"
                return
            index = (index + 1) % size
    return False

def search(*key):
   for key in key:
    found = False
    index = key % size
    start = index

    while table[index] is not None:
        if key == table[index]:
            found = True
            print(found)
            break
        elif key != table[index]:
           print(found)
           break
            
        index = (index + 1) % size
        if start == index:
            break
   return False
    

insert(10,20,30,50,90)
delete(20)
search(30,80,90,100,50)
print(table)'''


size = 10

for i in range(2,size+2):
    count = 0
    for j in range(2,i+1):
        if i % j == 0:
            count+=1
    if count == 1:
     print(i,end=" ")
print()


for i in range(size-1,1,-1):
   count = 0
   for j in range(2,i+1):
      if i % j == 0:
         count+=1
   if count == 1:
      print(i)
      break

