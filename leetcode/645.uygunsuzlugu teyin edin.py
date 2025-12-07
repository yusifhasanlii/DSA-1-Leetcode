nums = list(map(int,input().split()))

a = []
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i] == nums[j]:
            nums[i+1] = i + 2
            a.append(i+1)
            a.append(i+2)
print(a)