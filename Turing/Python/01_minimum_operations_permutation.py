
"""
Platform: Turing
Category: Python
Problem: Minimum Operations to Convert an Array into a Permutation

PROBLEM STATEMENT:
Given an array of n integers, an operation allows you to
increment or decrement any element by 1.

Find the minimum number of operations required to transform
the array into a permutation of the first n positive integers:
[1, 2, ..., n].

EXAMPLE 1:
Input:
    nums = [3, 2, 1]

Output:
    0

EXAMPLE 2:
Input:
    nums = [4, 1, 4, 2]

Output:
    1

APPROACH:
1. Sort the input array.
2. Pair each element with its corresponding target value
   from 1 to n.
3. Calculate the absolute difference.
4. Sum all differences.

TIME COMPLEXITY: O(n log n)
SPACE COMPLEXITY: O(n)
"""

def minimum_operations_to_permutation(nums: list[int]) -> int:
    sorted_nums = sorted(nums)

    operations = 0

    for i, num in enumerate(sorted_nums, start=1):
        operations += abs(num - i)

    return operations


if __name__ == "__main__":
    nums = [4, 1, 4, 2]
    result = minimum_operations_to_permutation(nums)

    print(result)
