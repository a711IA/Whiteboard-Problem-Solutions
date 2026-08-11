# Abdulla Al seiari
# 8-2-2026
# Lab 11
#
# This program solves the Two Sum problem using
# both nested loops and dictionaries.

def twoSumLoops(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i, j]

    return []


def twoSumDict(numbers, target):
    seen = {}

    for index, value in enumerate(numbers):
        difference = target - value

        if difference in seen:
            return [seen[difference], index]

        seen[value] = index

    return []


def twoSumLoopsAll(numbers, target):
    answers = []

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                answers.append([i, j])

    return answers


def twoSumDictAll(numbers, target):
    answers = []
    seen = {}

    for index, value in enumerate(numbers):
        difference = target - value

        if difference in seen:
            for previous_index in seen[difference]:
                answers.append([previous_index, index])

        if value not in seen:
            seen[value] = []

        seen[value].append(index)

    return answers


def main():
    numbers = [2, 7, 11, 15, 3, 6, 4, 5]
    target = 9

    print("Numbers:", numbers)
    print("Target:", target)
    print()

    print("twoSumLoops():")
    print(twoSumLoops(numbers, target))
    print()

    print("twoSumDict():")
    print(twoSumDict(numbers, target))
    print()

    print("twoSumLoopsAll():")
    print(twoSumLoopsAll(numbers, target))
    print()

    print("twoSumDictAll():")
    print(twoSumDictAll(numbers, target))


if __name__ == "__main__":
    main()