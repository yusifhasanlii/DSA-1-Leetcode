arr = list(map(int,input().split()))
arr = list(set(arr))
arr.sort(reverse=True)


if len(arr)>=3:
    print(arr[2])
else:
    print(arr[0])