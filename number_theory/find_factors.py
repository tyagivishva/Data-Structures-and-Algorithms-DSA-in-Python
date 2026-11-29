# Question - List all positive factors of a positive integer in sorted order.
# Concept - Check candidates up to the square root. Each divisor gives a partner by
# division.
# Complexity - O(sqrt(n) + f log f) time and O(f) space, where f is the number of factors.


from math import sqrt
def check_factor(num):
    result = []
    for i in range(1, int(sqrt(num) +1)):
        if (not num % i):
            result.append(i)
            # A perfect square has one middle factor, so add it only once.
            if(i != num // i):
                result.append(num//i)
    result.sort()
    return result


res = check_factor(16)


for f in res:
    print(f)
