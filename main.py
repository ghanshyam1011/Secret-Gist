import sys

def calculate_sum(nums, i):
    if i == len(nums):
        return 0

    val = nums[i]

    if val <= 0:
        return (val ** 4) + calculate_sum(nums, i + 1)
    else:
        return calculate_sum(nums, i + 1)


def process_test_cases(t, lines, index):
    if t == 0:
        return

    x = int(lines[index])
    nums = list(map(int, lines[index + 1].split()))

    if len(nums) != x:
        print(-1)
    else:
        print(calculate_sum(nums, 0))

    process_test_cases(t - 1, lines, index + 2)


def main():
    lines = sys.stdin.read().strip().split('\n')
    t = int(lines[0])
    process_test_cases(t, lines, 1)


if __name__ == "__main__":
    main()