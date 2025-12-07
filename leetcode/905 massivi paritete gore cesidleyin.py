arr = list(map(int,input().split()))
tek = []
cut = []
for i in range(len(arr)):
    if arr[i] % 2 == 0:
        cut.append(arr[i])
    else:
        tek.append(arr[i])
        
result = cut + tek
print(result)