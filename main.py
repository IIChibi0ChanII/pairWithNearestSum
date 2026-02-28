def AdditionToTarget(arr, target):
    if len(arr) < 2:
        return -1
    
    arr = sorted(arr)
    leftPointer = 0
    rightPointer = len(arr) - 1
    
    closest_pair = (arr[leftPointer], arr[rightPointer])
    smallest_diff = abs(arr[leftPointer] + arr[rightPointer] - target)

    while leftPointer < rightPointer:
        result = arr[leftPointer] + arr[rightPointer]
        current_diff = abs(result - target)

        if current_diff < smallest_diff:
            smallest_diff = current_diff
            closest_pair = (arr[leftPointer], arr[rightPointer])

        if result < target:
            leftPointer += 1
        elif result > target:
            rightPointer -= 1
        else:
            return (arr[leftPointer], arr[rightPointer])

    return closest_pair

arr = [5,3,-6,7,-9,7] 
target = 0

print(AdditionToTarget(arr,target))