arr = [1, 2, 1, 3, 2, 1]
hash = {}

for i in arr:
    if i in hash:
        hash[i] +=1
    else:
        hash[i] = 1
print(hash)

d = {1:2}
print(1 in d)

