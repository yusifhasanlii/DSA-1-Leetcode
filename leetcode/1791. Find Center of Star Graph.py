edges = [[1,2],[2,3],[4,2]]

if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
    print(edges[0][0])
else:
    print(edges[0][1])