mat = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
row = 3
cols = 3
T = []
for i in range(row):
    C = []
    for j in range(cols):
        C.append(mat[j][i])
    T.append(C)
    
print(T)