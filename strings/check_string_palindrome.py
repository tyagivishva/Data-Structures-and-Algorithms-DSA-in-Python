# Question - Check whether a string reads the same in either direction.
# Concept - Compare the ends and move inward. The second definition replaces the loop
# version under the same name.
# Complexity - For a range of n characters, both take O(n) worst-case time. The loop uses
# O(1) extra space and recursion uses O(n).


def is_palindrome(s, left, right):

    # Each pass checks one pair of characters.
    while(left < right):
        if (s[left] != s[right]):
            return False
        left += 1
        right -= 1
    return True


def is_palindrome(s, left, right):
    # Meeting or crossing means every pair matched.
    if (left >= right):
        return True
    if (s[left] != s[right]):
        return False

    return is_palindrome(s, left + 1, right - 1)


s = "nitin"
print(is_palindrome(s,0, len(s) - 1 ))
