list = list(map(int,input().split()))
key = int(input())

for i in range(len(list)):
    if key == list[i]:
        print(f"Key is found at index - {list.index(key)}")
        break