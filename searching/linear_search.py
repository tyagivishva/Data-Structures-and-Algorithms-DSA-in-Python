# Question - Find the index of the first occurrence of a target, or return -1 if it is
# missing.
# Concept - Look at each value in order until one matches. The list can be in any order.
# Complexity - O(n) worst-case time, O(1) best-case time, and O(1) extra space.


def linear_search(nums, target):
    n = len(nums)

    for i in range(n):
        # Return immediately so repeated targets give the first index.
        if(nums[i] == target):
            return i

    return -1


nums = [9,11, 5, 7, 1, 6, 7]
target = 6
target_idx = linear_search(nums, target)
print(target_idx)
