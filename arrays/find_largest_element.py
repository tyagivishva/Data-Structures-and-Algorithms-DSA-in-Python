# Question - Find the largest value in a nonempty list.
# Concept - Start with the first value and replace it whenever a larger one appears.
# Complexity - O(n) time and O(1) extra space.


def largest(nums):
    # Starting with a real element also works for all-negative lists.
    largest = nums[0]
    n = len(nums)
    for i in range(n):
        largest = max(largest, nums[i])
    return largest
