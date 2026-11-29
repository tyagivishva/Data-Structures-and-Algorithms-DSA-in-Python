# Question - Check whether a non-negative integer reads the same backward and forward.
# Concept - Build the reversed number one digit at a time, then compare it with the
# original.
# Complexity - O(d) time and O(1) extra space, where d is the number of digits.


def check_palindrome(n):
    num = n
    result = 0
    while(num):
        ld = num % 10
        # Shift the reversed digits left one place before appending the next digit.
        result = (result * 10) + ld
        num //= 10


    if (n == result):
        return True

    return False


check1 = check_palindrome(1221)
check2 = check_palindrome(1234)


print(check1, check2)
