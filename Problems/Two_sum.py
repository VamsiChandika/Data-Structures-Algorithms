nums = [2, 7, 11, 15]
target = 9

hash_map = {}


for i in range(len(nums)):
    complement = target - nums[i]
    

    if complement in hash_map:
        print([hash_map[complement], i])
        break

    hash_map[nums[i]] = i

    
