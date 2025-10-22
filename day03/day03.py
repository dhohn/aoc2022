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


def to_ord(char):
    if char.islower():
        return ord(char) - ord("a") + 1
    else:
        return ord(char) - ord("A") + 1 + 26


lines = [ list(map(to_ord, line)) for line in lines ]


def part1(lines=lines):
    rucksacks = [ [ line[:len(line)//2],
                    line[len(line)//2:] ] for line in lines ]
    
    commons = []
    for r in rucksacks:
        common = set(r[0]).intersection( set(r[1]) )
        commons += [common.pop()]
    
    return sum(commons)

def part2(lines=lines):
    commons = []
    for i in range(0, len(lines), 3):
        elves = lines[i:i+3]
        common = set.intersection(*map(set, elves))
        commons += [common.pop()]
    
    return sum(commons)

# submit(part1(), part="a")
# submit(part2(), part="b")


