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

lines = [ line.split(",") for line in lines ]
lines = [ list(map(lambda x: x.split("-"), line)) for line in lines ]
lines = [ [ list(map(int, pair)) for pair in line ] for line in lines ]


def full_contains(sec1, sec2):
    len1 = sec1[1] - sec1[0] + 1
    len2 = sec2[1] - sec2[0] + 1
    
    # assign such that sec1 larger or equal to sec2
    if len2 > len1:
        sec1, sec2 = sec2, sec1
        
    if sec2[0] >= sec1[0] and \
       sec2[1] <= sec1[1]:
        return True
    
    return False


def partial_contains(sec1, sec2):
    # sort by start, end
    sec1, sec2 = sorted(tuple(sec) for sec in [sec1, sec2])
    
    if sec2[0] > sec1[1]:
        return False
    
    return True


def part1(lines=lines):
    full_contained = [ full_contains(*line) for line in lines ]
    return sum (full_contained)

def part2(lines=lines):
    partial_contained = [ partial_contains(*line) for line in lines ]
    return sum(partial_contained)

# submit(part1(), part="a")
# submit(part2(), part="b")


