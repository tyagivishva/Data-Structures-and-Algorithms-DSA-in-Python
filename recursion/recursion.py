# Question - Practice printing and summing values by having a function call itself.
# Concept - Each call works on a smaller problem. A base case stops the calls, and work
# after a call happens as the stack unwinds.
# Complexity - Each example takes O(n) time and O(n) stack space for n steps.


def func(x, n):
    print(x)
    # Count down the remaining prints. Start with a positive count.
    n -= 1
    if (n == 0):
        return
    func(x,n)

func(15,4)


def tail_recc(n):
    if n == 0:
        return

    # Recurse before printing so the numbers come out in ascending order.
    tail_recc(n-1)
    print(n)


tail_recc(15)


print("----")
# Carry the running total to the next call. The later func definition replaces this one.
def func(sum, i, n):
    if i > n:
        print(sum)
        return
    func(sum + i, i + 1, n)

def func(n):
    if n == 1:
        return 1
    # Add the current number when the smaller sum comes back.
    return n + func(n - 1)


print(func(4))
