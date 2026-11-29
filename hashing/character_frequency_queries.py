# Question - Answer how often each requested lowercase letter appears in a string.
# Concept - Use a 26-slot frequency list. Subtract the character code for a to map letters
# to indices 0 through 25.
# Complexity - O(n + q) time for n characters and q queries. The count list uses O(1) extra
# space.


def character_hashing(s , q):
    hash_list = [0] * 26

    for ch in s:
        ascii_val = ord(ch)
        idx = ascii_val - 97
        hash_list[idx] += 1

    # The counts are ready, so each query is one lookup.
    for ch in q:
        ascii_val = ord(ch)
        idx = ascii_val - 97
        print(hash_list[idx])


s = "adsdfuhsiuidshfdivbasshfsdibvdsiuv"
q = ['a', 's', 'k', 'g', 'e', 'd', 'i', 'v']

character_hashing(s,q)
