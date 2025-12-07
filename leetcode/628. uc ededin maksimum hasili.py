nums = list(map(int,input().split()))
nums.sort(reverse=True)
 
hasil = nums[0] * nums[1] * nums[2]
print(hasil)