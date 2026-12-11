#Implement Hill Climbing Algorithm
# Define objective height values across positions and start at index 0
height = [1,2,4,7,6,3]
pos = 0
# Greedily step to the next position while height increases
while True:
    current = height[pos]
    if pos + 1 < len(height) and height[pos + 1] > current:
        pos = pos + 1
    else:
        break
# Output local/peak position found and its height
print("Best Position:",pos)
print("Maximum Height:",height[pos])
