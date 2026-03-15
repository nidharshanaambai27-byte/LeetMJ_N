t = int(input())

while t > 0:
    n = int(input())
    d = list(map(int, input().split()))
    
    is_non_decreasing = True
    
    # Check if array is non-decreasing
    for i in range(1, n):
        if d[i] < d[i-1]:
            is_non_decreasing = False
            break
    
    if is_non_decreasing:
        print("Yes")
    else:
        print("No")
    
    t -= 1