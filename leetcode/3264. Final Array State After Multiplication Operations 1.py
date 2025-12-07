def getFinalState(nums, k, multiplier):
    for _ in range(k):
        min_val = min(nums)
        

        idx = nums.index(min_val)
        

        nums[idx] = nums[idx] * multiplier
        
    return nums

nums1 = [2, 1, 3, 5, 6]
k1 = 5
multiplier1 = 2
print("Nəticə 1:", getFinalState(nums1, k1, multiplier1)) 

nums2 = [1, 2]
k2 = 3
multiplier2 = 4
print("Nəticə 2:", getFinalState(nums2, k2, multiplier2)) 