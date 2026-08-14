nums = [3,2,2,3,2,3,4]
k = 0
val = 3
for i in range(len(nums)):
    if nums[i] != val:
        nums[k] = nums[i]
        k+=1
print(k)