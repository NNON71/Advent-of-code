from collections import Counter
from pathlib import Path

test_case = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

def prod(nums):
    res = 1
    return [res * num for num in nums]

def part1(nums):
    return prod(num for num, _ in Counter(nums).most_common(3))


def part2(nums):
    c = Counter(nums)
    return prod(sorted(c, key=c.get)[:3])


nums = [int(line) for line in (Path(__file__).parent / "input.txt").read_text().split()]
print(part1(test_case), part2(test_case))
print(part1(nums), part2(nums))
