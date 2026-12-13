
"""
Platform: Turing
Category: Python
Problem: Frog Feast

PROBLEM STATEMENT:
There are several frogs positioned on a line. Each frog has:
- A position represented by x[i].
- A tongue size represented by s[i].

There are also flies positioned on the same line.
The position of each fly is represented by y[j].

A frog can eat a fly if the distance between the frog
and the fly is less than or equal to the frog's tongue size.

Calculate how many flies each frog can eat.

INPUT:
    x = List of frog positions.
    s = List of corresponding tongue sizes.
    y = List of fly positions.

OUTPUT:
    A list containing the number of flies each frog can eat.

EXAMPLE 1:
Input:
    x = [1, 4, 5]
    s = [2, 3, 5]
    y = [2, 3, 5]

Output:
    [2, 3, 3]

EXAMPLE 2:
Input:
    x = [3]
    s = [5]
    y = [7, 1, 2, 6, 4, 5, 3, 0, 8]

Output:
    [9]


APPROACH 1: BRUTE FORCE (NESTED LOOPS)

LOGIC:
1. Iterate through each frog.
2. Retrieve its corresponding tongue size.
3. Iterate through every fly.
4. Calculate the absolute distance between the frog and fly.
5. If the distance is less than or equal to the tongue size,
   increment the fly count.
6. Append the count to the result list.

TIME COMPLEXITY:
    O(F * N)
    F = Number of frogs
    N = Number of flies

AUXILIARY SPACE COMPLEXITY:
    O(1), excluding the output list.

NOTE:
An optimized approach using sorting and binary search
will be added after implementation and testing.
"""


# Approach 1: Brute Force - Nested Loops

def frog_feast(x: list[int], s: list[int], y: list[int]) -> list[int]:
    flies = []

    for i, frog in enumerate(x):
        fly_count = 0
        tongue_size = s[i]

        for fly in y:
            if abs(fly - frog) <= tongue_size:
                fly_count += 1

        flies.append(fly_count)

    return flies


# Executable Test Section

if __name__ == "__main__":

    # Example 1
    x = [1, 4, 5]
    s = [2, 3, 5]
    y = [2, 3, 5]

    result = frog_feast(x, s, y)

    print("Example 1:", result)
    assert result == [2, 3, 3]

    # Example 2
    x = [3]
    s = [5]
    y = [7, 1, 2, 6, 4, 5, 3, 0, 8]

    result = frog_feast(x, s, y)

    print("Example 2:", result)
    assert result == [9]

    print("All test cases passed!")
