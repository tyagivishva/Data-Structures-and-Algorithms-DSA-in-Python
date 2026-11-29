# Question - Sort a list in place using the first element of each range as a pivot.
# Concept - Partition around the pivot, put it in its final position, and recursively sort
# the ranges on either side.
# Complexity - O(n log n) average time and O(n²) worst-case time. Stack space is O(log n) on
# average and O(n) in the worst case.


def partition(nums, low, high):
    pivot = nums[low]
    i , j = low, high

    # Scan inward to find values that belong on opposite sides of the pivot.
    while(i < j):
        while(nums[i] <= pivot and i <= high -1):
            i += 1
        while(nums[j] > pivot and j >= low + 1):
            j -= 1
        if(i < j):
            nums[i], nums[j] = nums[j], nums[i]
    # Put the pivot at the split point and return its index.
    nums[low], nums[j] = nums[j], nums[low]
    return j

def quick_sort(nums, low, high):
    if(low < high):
        part_idx = partition(nums, low, high)
        quick_sort(nums, low, part_idx - 1)
        quick_sort(nums, part_idx + 1, high)


nums = [1,3,5,6,8,3,7,3,8,2,7,4,8,2,8,3]
quick_sort(nums, 0, len(nums) - 1)
print(nums)
