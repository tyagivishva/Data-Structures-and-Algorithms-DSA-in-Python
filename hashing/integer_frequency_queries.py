# Question - Answer frequency queries after counting the values in a list once.
# Concept - Use the value as an index for the fixed range 1 through 10, or use a dictionary
# for a general range.
# Complexity - For n values and m queries, the list takes O(n + m) time and O(1) space. The
# dictionary takes O(n + m) expected time and O(u) space for u distinct values.


def hashing_usinglist(n, m):
    # Slot zero is unused so values 1 through 10 can be used directly as indices.
    hash_list = [0] * 11

    for num in n:
        hash_list[num] += 1


    for num in m:
        if num < 1 or num > 10:
            print("0")
        else:
            print(hash_list[num])

def hashing_dictionary(n, m):
    hash_map = dict()
    for num in n:
        hash_map[num] = hash_map.get(num, 0) + 1

    for num in m:
        print(hash_map.get(num, 0))


n = [1,3,5,2,3,5,6,7,4,2,10,3,6,3,6,8,9,7,6,9,5,2]
m = [1,5,2,6,7,5,3,76,754,56,4,7,9,98,7,9,7,76]

hashing_usinglist(n, m)
print("---")
hashing_dictionary(n, m)
