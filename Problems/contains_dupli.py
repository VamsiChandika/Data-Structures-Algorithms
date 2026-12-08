nums = [1,2,3,4,5]
hash = set()
for i in nums:
    if i in hash:
        print("Duplicate Found")
        break
    hash.add(i)
else: 
     print("Duplicate Not Found")

