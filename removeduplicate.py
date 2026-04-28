
def remove(arr):
    seen = set()
    n = len(arr)
    for i in range(n):
        if arr[i] not in seen:
            seen.add(arr[i])
    result = list(seen)
    return result

arr = [1,2,2,2,3,4,5]
print(remove(arr))
