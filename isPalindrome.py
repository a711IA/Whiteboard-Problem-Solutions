# Abdulla Al seiari
# 8-2-2026
# Lab 11
#
# This program checks whether a string is a palindrome
# using both an iterative and a recursive method.

def isPalindromeIterative(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


def isPalindromeRecursive(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return isPalindromeRecursive(s[1:-1])


def main():
    testVal = input("Please Enter a String: ")

    answer1 = isPalindromeIterative(testVal)
    print("Iterative:", answer1)

    answer2 = isPalindromeRecursive(testVal)
    print("Recursive:", answer2)


if __name__ == "__main__":
    main()