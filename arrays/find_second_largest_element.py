# Question - Find the second-largest distinct value in a list.
# Concept - Keep the two largest distinct values seen so far. The result stays negative
# infinity if there is no runner-up.
# Complexity - O(n) time and O(1) extra space.


def findSecondLargest(nums):
    largest = float('-inf')
    s_largest = float('-inf')
    n = len(nums)

    for i in range(n):
        if(nums[i] > largest):
            # A new maximum makes the old maximum the runner-up.
            s_largest = largest
            largest = nums[i]

        # Skip repeats of the maximum when checking the runner-up.
        elif(nums[i] > s_largest and nums[i]!= largest):
            s_largest = nums[i]
    return s_largest
