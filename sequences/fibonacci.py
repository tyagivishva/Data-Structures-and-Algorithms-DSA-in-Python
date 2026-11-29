# Question - Find the nth Fibonacci number, starting with F(0) = 0 and F(1) = 1.
# Concept - Add the previous two terms. The loop definition replaces the recursive one under
# the same name.
# Complexity - Recursion takes O(2^n) time as an upper bound and O(n) stack space. The loop
# takes O(n) time and O(1) extra space.


def fibonacci_number(n):
    if (n == 0 or n == 1):
        return n
    # The two branches repeat many of the same calculations.
    return fibonacci_number(n - 1) + fibonacci_number(n - 2)

def fibonacci_number(n):
    if(n <= 1):
        return n
    # Keep just the last two terms needed for the next addition.
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    return prev1


print(fibonacci_number(8))
