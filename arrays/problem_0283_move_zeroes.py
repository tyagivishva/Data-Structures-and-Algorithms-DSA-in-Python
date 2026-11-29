# Question - Move all zeroes to the end of a list in place while keeping the other values in
# order.
# Concept - Use one index for the next zero to fill and another to look ahead for a nonzero
# value.
# Complexity - O(n) time and O(1) extra space.


class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if(n == 1):
            return
        i = 0
        j = 1
        while(j < n):
            # Move past values that are already in the right place.
            if(nums[i] != 0):
                i += 1
                j = max(j, i + 1)

            elif(nums[j] != 0):
                # Fill the gap with the next nonzero value to preserve its order.
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j += 1
            # Keep looking if the scan finds another zero.
            else:
                j += 1
