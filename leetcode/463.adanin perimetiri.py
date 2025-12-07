arr = list(map(int,input().split()))
sum = 0
for i in range(len(arr)):
    if arr[i] == 1:
        sum+=4
        
print(sum)