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


def find_marker(line, n=4): 
    for i in range(len(line)):
        unique = count_unique(line[i:i+n])
        if unique == n:
            return i+n


def count_unique(chars):
    d = {}
    for char in chars:
        if char not in d:
            d[char] = 1
        else:
            d[char] =+ 1
    return len(d)


def part1(lines=lines):
    return find_marker(lines[0], n=4)

def part2(lines=lines):
    return find_marker(lines[0], n=14)

# submit(part1(), part="a")
# submit(part2(), part="b")


