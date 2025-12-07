image = [
    [1,1,0],
    [1,0,1],
    [0,0,0]
]

n = len(image)

for i in range(n):
    image[i] = image[i][::-1]
    image[i] = [1 - x for x in image[i]]

print(image)