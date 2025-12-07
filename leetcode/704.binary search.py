nums = list(map(int,input().split()))
point = int(input())
for i in range(len(nums)):
    if point == nums[i]:
        print(i)