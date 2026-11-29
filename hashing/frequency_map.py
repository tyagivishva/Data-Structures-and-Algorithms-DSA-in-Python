# Question - Build a dictionary that counts how often each value appears in a list.
# Concept - One version checks whether a key exists. The other uses get with a default of
# zero.
# Complexity - Both take O(n) expected time and O(u) space for u distinct values.


def frequency_map(num):
    frequency_map = dict()
    for i in range(0, len(num)):
        # Increment a value we have seen, or start its count at one.
        if num[i] in frequency_map:
            frequency_map[num[i]] += 1
        else:
            frequency_map[num[i]] = 1

    return frequency_map


def hash_map(num):
    hash_map = dict()
    for i in range(0, len(num)):
        # An unseen value starts from zero before the increment.
        hash_map[num[i]] = hash_map.get(num[i], 0) + 1

    return hash_map


num = [4,2,5,6,2,5,6,2,6,2,5,3,5,3,4,5,3]
map1 = frequency_map(num)
map2 = hash_map(num)
print(map1)
print(map2)
