arr = [4, 5, 1, 2, 5, 0, 4]

hash = {}

for i in arr:
    if i in hash:
        hash[i] += 1
    else:
        hash[i] = 1

for i in arr:
    if hash[i] > 1:
        print(i)
        break
    
