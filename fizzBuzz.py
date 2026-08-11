# Abdulla Al seiari
# 8-2-2026
# Lab 11
#
# This program solves the Fizz Buzz problem using
# both a modulus approach and a dictionary approach.

def fizzBuzzModulus(n):
    result = []

    for i in range(1, n + 1):
        output = ""

        if i % 3 == 0:
            output += "Fizz"

        if i % 5 == 0:
            output += "Buzz"

        if i % 7 == 0:
            output += "Bazz"

        if output == "":
            output = str(i)

        result.append(output)

    return result


def fizzBuzzDict(n):
    result = []

    rules = {
        3: "Fizz",
        5: "Buzz",
        7: "Bazz"
    }

    for i in range(1, n + 1):
        output = ""

        for divisor in rules:
            if i % divisor == 0:
                output += rules[divisor]

        if output == "":
            output = str(i)

        result.append(output)

    return result


def main():
    number = int(input("Please Enter an Integer: "))

    answer1 = fizzBuzzModulus(number)
    print("Modulus:", answer1)

    answer2 = fizzBuzzDict(number)
    print("Dictionary:", answer2)


if __name__ == "__main__":
    main()