import os

try:
    from aocd import data, lines, submit
    from aocd import numbers
except ValueError:
    numbers = []
except ImportError:
    numbers = []
    with open("input","r") as f:
        lines = list(map(str.strip, f.readlines()))

if not os.path.exists("input"):
    with open("input","w") as f:
        f.write(data)



import numpy as np

calories = []
for elf in data.split("\n\n"):
    calories += [list(map(int, elf.split("\n")))]

sums = list(map(sum, calories))    


def part1(lines=lines):
    return max(sums)

def part2(lines=lines):
    return sum(sorted(sums)[-3:])

# submit(part1(), part="a")
# submit(part2(), part="b")


