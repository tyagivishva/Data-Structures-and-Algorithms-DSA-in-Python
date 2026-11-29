# Question - Compute the factorial of a non-negative integer.
# Concept - Multiply n by the factorial of n - 1 until reaching 0 or 1, whose factorial is
# 1.
# Complexity - O(n) time and O(n) stack space, counting each multiplication as one step.


def factorial(n):
    if (n < 0):
        return
    # These known values stop the recursive calls.
    elif (n == 0 or n == 1):
        return 1
    else :
        return n * factorial(n-1)

print(factorial(5))
