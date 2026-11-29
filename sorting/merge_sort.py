# Question - Sort a list by splitting it into halves and merging them back in order.
# Concept - Sort each half recursively, then repeatedly take the smaller front value from
# the two sorted halves.
# Complexity - O(n log n) time and O(n) extra space, including slices, merge lists, and the
# recursion stack.


def merge_array(left, right):
    result = []
    i, j = 0, 0
    n = len(left)
    m = len(right)

    while(i < n and j < m):
        if(left[i] <= right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Once one half is empty, the rest of the other half is already sorted.
    if(i < n):
        while(i < n):
            result.append(left[i])
            i += 1

    elif(j < m):
        while(j < m):
            result.append(right[j])
            j += 1

    return result

def merge_sort(arr):
    # A list with zero or one item is already sorted.
    if(len(arr) <= 1):
        return arr

    mid = len(arr) // 2
    left = arr[: mid]
    right = arr[mid: ]
    left_arr = merge_sort(left)
    right_arr = merge_sort(right)

    return merge_array(left_arr, right_arr)


arr = [4,2,3,10,7,1,8,7,2,5,0]
sorted = merge_sort(arr)
print(sorted)
