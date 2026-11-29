# Question - Reverse a list in place using recursion.
# Concept - Swap the two ends and repeat on the smaller range between them.
# Complexity - O(n) time and O(n) space for the recursion stack, where n is the range
# length.


def arr_reverse(arr, left, right):
    # Stop when the indices meet or cross.
    if (left >= right):
        return arr
    arr[left], arr[right] = arr[right], arr[left]
    arr_reverse(arr, left + 1, right - 1)

arr = [2,5,7,8,3,6,3,7,9,1,8]
arr_reverse(arr, 0, len(arr) - 1)
print(arr)
