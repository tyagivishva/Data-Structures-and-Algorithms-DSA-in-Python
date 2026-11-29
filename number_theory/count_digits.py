# Question - Count the decimal digits of a positive integer.
# Concept - Repeated division removes one digit per step. The log approach estimates the
# count from the highest power of ten.
# Complexity - The loop takes O(d) time for d digits. The log approach is treated as O(1)
# for fixed-size inputs. Both use O(1) extra space.


def number_count(num):
    count = 0

    while(num):
        # Drop the last digit and count it.
        num //= 10
        count += 1

    return count

import math
def number_counter_log_approach(num):
    # For positive inputs, floor(log10(num)) + 1 gives the digit count in exact arithmetic.
    return int(math.log10(num) + 1)


count = number_count(5883)
count1 = number_counter_log_approach(5883)

print(count, count1)
