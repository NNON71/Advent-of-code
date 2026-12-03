from pathlib import Path


pattern = [
    [6, 1, 2, 3, 4, 5],
    [5, 6, 1, 2, 3, 4],
    [4, 5, 6, 1, 2, 3],
    [3, 4, 5, 6, 1, 2],
    [2, 3, 4, 5, 6, 1],
    [1, 2, 3, 4, 5, 6]
]
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def part1(command):
    # res = 0
    # pos = 0
    # for ch in command:
    #     idx = waypoints[ch]
    #     res += pattern[pos][idx]
    #     pos = (pos + pattern[pos][idx]) % 6
    # return res

    res = 0
    pos = 0
    for ch in command:
        idx = waypoints[ch]
        res += (idx - pos - 1) % 6 + 1
        pos = idx
    return res

test_case = "rybryb" # 32
def part2(command):
    # res = 0
    # pos = 0
    # inst = ["r", "o", "y", "g", "b", "v"]
    # command = [c for c in command]
    # while command:
    #     _max = [0, float('-inf')]
    #     for ch in command:
    #         idx = waypoints[ch]
    #         if pattern[pos][idx] > _max[1]:
    #             _max = [idx, pattern[pos][idx]]
    #     command.remove(inst[_max[0]])
    #     res += _max[1]
    #     pos = (pos + pattern[pos][_max[0]]) % 6
    # return res

    n = len(command)
    non_r = [waypoints[c] for c in command if c != "r"]
    return 6 * n if not non_r else 6 * (n - 1) + min(non_r)

command = str((Path(__file__).parent / "input.txt").read_text().strip())
print(part1(command=command))
print(part2(command=command))

"""
rybryb


"""
