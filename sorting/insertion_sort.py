# Question - Sort a list in ascending order by inserting each item into the sorted prefix.
# Concept - Save the current item, shift larger values right, and put the item in the gap.
# Complexity - O(n²) average and worst-case time, O(n) best-case time, and O(1) extra space.


def insertion_sort(nums):
    n = len(nums)
    for i in range(0, n):
        # Save the value before shifting overwrites its position.
        key = nums[i]
        j = i - 1
        while(j >= 0 and nums[j] > key):
            nums[j + 1] = nums[j]
            j -= 1

        # The gap is just after the last value that did not need to move.
        nums[j + 1] = key
