# Question - Print the digits of a positive integer from right to left.
# Concept - Use the remainder to read the last digit and integer division to remove it.
# Complexity - O(d) time and O(1) extra space, where d is the number of digits.


def extract_number(num):
    rem = 0
    while(num):
        # For 5873, the first remainder is 3.
        rem = num % 10
        print(rem)
        num //=10


extract_number(5873)
