# Abdulla Al seiari
# 8-2-2026
# Lab 11
#
# This program reverses a string using both an iterative
# and a recursive method.

def reverseIterative(s):
    reversed_string = ""

    for character in s:
        reversed_string = character + reversed_string

    return reversed_string


def reverseRecursive(s):
    if len(s) <= 1:
        return s

    return reverseRecursive(s[1:]) + s[0]


def main():
    testVal = input("Please Enter a String: ")

    answer1 = reverseIterative(testVal)
    print("Iterative:", answer1)

    answer2 = reverseRecursive(testVal)
    print("Recursive:", answer2)


if __name__ == "__main__":
    main()