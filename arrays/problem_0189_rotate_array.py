# Question - Rotate a list k positions to the right in place.
# Concept - One approach uses slices. The other aims to reverse the two blocks and then
# reverse the whole list.
# Complexity - Both approaches are designed for O(n) time. Slicing uses O(n) extra space and
# three reversals use O(1).


def k_rotate(nums, k):
    n = len(nums)
    # Remove full turns and convert the right shift into a slice split.
    k = n - (k % n)
    nums[:] = nums[k:n] + nums[:k]

# This helper is intended to reverse an inclusive range. The calls pass the left index
# first.
def reverse(nums, right, left):
    while(left < right):
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        # The right index should move left toward the center.
        right += 1

def k_rotate2(nums, k):
    n = len(nums)
    k = k % n
    # Reverse the two blocks before reversing the entire list.
    reverse(nums, n - k, n - 1)
    reverse(nums, 0, n - k - 1)
    reverse(nums, 0, n - 1)

nums = [9,3,4,6,2,1,6,8,4,2]
k_rotate(nums,3)
print(nums)
k_rotate2(nums,4)
print(nums)
