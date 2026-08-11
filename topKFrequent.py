def topKFrequent(nums, k):
    count = {}

    for num in nums:
        count[num] = count.get(num, 0) + 1

    sorted_nums = sorted(count, key=count.get, reverse=True)

    return sorted_nums[:k]


if __name__ == "__main__":
    print(topKFrequent([1, 1, 1, 2, 2, 3], 2))
    print(topKFrequent([1], 1))