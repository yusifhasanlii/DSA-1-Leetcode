arr = list(map(int,input().split()))
b = 0
say = 0
for i in range(len(arr)):
    if arr[i] == 1:
        b+=1
        say = max(say,b)
    else:
        b = 0
print(say)