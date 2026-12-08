'''name = "programming"
l1=[]
for i in name:
    if i not in l1:
        l1+=[i]

for char in l1:
    count = 0
    for letter in name:
        if char == letter:
            count+=1
    print(f"{char}:{count},",end = "")'''

# Or

s = "banana"
d = {}

for ch in s:
    d[ch] = d.get(ch, 0) + 1

print(d)