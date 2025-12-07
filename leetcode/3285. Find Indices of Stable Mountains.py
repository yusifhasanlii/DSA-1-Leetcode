height_input = input().replace('[', '').replace(']', '')
height = list(map(int, height_input.split(',')))

threshold = int(input())

result = []
for i in range(1, len(height)):
    if height[i - 1] > threshold:
        result.append(i)

print(result)