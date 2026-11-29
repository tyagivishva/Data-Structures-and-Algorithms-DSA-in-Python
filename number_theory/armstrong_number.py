# Question - Check whether a non-negative integer equals the sum of the cubes of its digits,
# like 153.
# Concept - Peel off one digit at a time and add its cube to a running total. This version
# uses cubes regardless of the digit count.
# Complexity - O(d) time and O(1) extra space, where d is the number of digits.


def check_armstrong(n):
    num = n
    result = 0
    while(num):
        # The remainder gives the last digit. Integer division drops it.
        ld = num % 10
        result += ld**3
        num //= 10
    if (n == result):
        return True
    return False


check1 = check_armstrong(153)
check2 = check_armstrong(123)

print(check1, check2)
