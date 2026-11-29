# Question - Find the nth Fibonacci number, where the sequence starts with 0 and 1.
# Concept - Build the sequence in order, keeping only the previous two values.
# Complexity - O(n) time and O(1) extra space, counting each addition as one step.


class Solution(object):

    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """


        # The first two Fibonacci numbers are their own indices.
        if(n <= 1):
            return n
        prev2, prev1 = 0, 1

        for i in range(2, n + 1):
            # Add the previous two terms, then slide both saved values forward.
            curr = prev1 + prev2
            prev2 = prev1
            prev1 = curr
        return prev1
