arr1 = [1, 2, 3, 4, 5]
arr2 = [3, 4, 5, 6, 7]
s = set(arr2)
l3 = [i for i in arr1 if i in s]
print(l3)