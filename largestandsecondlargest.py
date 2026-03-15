t = int(input())

while t > 0:
    n = int(input())
    a = list(map(int, input().split()))
    
    # Remove duplicates by converting to set, then sort in descending order
    distinct_values = sorted(set(a), reverse=True)
    
    # The maximum sum is the sum of the two largest distinct values
    result = distinct_values[0] + distinct_values[1]
    
    print(result)
    t -= 1