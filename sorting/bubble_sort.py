# Question - Sort a list in ascending order by swapping adjacent elements.
# Concept - Each pass pushes the largest remaining value to the end of the unsorted part.
# Complexity - O(n²) average and worst-case time, O(n) best-case time, and O(1) extra space.


def bubble_sort(nums):
    n = len(nums)
    for i in range(n - 1):
        swapped = False

        # Skip the tail that earlier passes already put in order.
        for j in range(n - 1 - i):
            if(nums[j] > nums[j + 1]):
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True

        # A pass with no swaps means the list is sorted.
        if not swapped:
            break

    return nums

nums = [3,7,9,8,3,1,4,2]
bubble_sort(nums)
print(nums)
