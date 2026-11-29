# Question - Check whether a list is sorted in nondecreasing order.
# Concept - Compare neighbors. Equal values are allowed, and a descending pair is enough to
# stop.
# Complexity - O(n) worst-case time and O(1) extra space.


def isSorted(nums):
    n = len(nums)

    for i in range(0, n - 1):
        # A larger value before a smaller one breaks the ordering.
        if(nums[i] > nums[i + 1]):
            return False
    return True
