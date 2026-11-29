# Question - Practice sorting by repeatedly selecting the smallest remaining value.
# Concept - Find the minimum in the unsorted suffix and swap it into the next position. The
# swap is unfinished in this example.
# Complexity - O(n²) time for the comparisons and O(1) extra space.


def selection_sort(nums):
    n = len(nums)
    for i in range(n - 1):
        # Track the index of the smallest value found in the unsorted suffix.
        min = i
        for j in range(i + 1, n):
            if(nums[j] < nums[min]):
                min = j
        # The intended swap uses i and min. This line currently leaves the list unchanged.
        nums[j],

list1 = [2,6,1,9,6,3,7,9,1,3,2,7]
selection_sort(list1)
print(list1)
