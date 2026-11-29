# Question - Rotate a list one position to the right in place.
# Concept - Move the last item to the front, using either slices or a backward shift.
# Complexity - Both take O(n) time. Slicing uses O(n) extra space. Shifting uses O(1).


def right_rotate(nums):
    # Assign to the full slice so callers keep the same list.
    nums[:] = nums[-1:] + nums[:-1]

def right_rotate1(nums):
    n = len(nums)
    # Save the last value before shifting overwrites it. This version needs a nonempty list.
    temp = nums[n - 1]
    # Work backward so each value is read before its slot gets overwritten.
    for i in range(n - 2, -1, -1):
        nums[i + 1] = nums[i]
    nums[0] = temp

a = [1,4,5,6,7]
right_rotate(a)
print(a)
right_rotate1(a)
print(a)
