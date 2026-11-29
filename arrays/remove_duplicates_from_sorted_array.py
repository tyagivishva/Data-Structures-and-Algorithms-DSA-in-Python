# Question - Move the unique values of a sorted list to the front and return how many there
# are.
# Concept - Duplicates are adjacent, so keep one index at the last unique value and use
# another to scan ahead.
# Complexity - The intended two-pointer pass takes O(n) time and O(1) extra space.


def remove_duplicates(nums):
    n = len(nums)

    if(n == 1):
        return 1

    # The intended starting indices are 0 and 1. This line reads i before assigning it.
    i, j = 0, i + 1

    while(j < n):
        if nums[j] != nums[i]:
            # The next unique value belongs immediately after the ones already kept.
            i += 1
            nums[i], nums[j] = nums[j], nums[i]
        j += 1

    return i + 1
