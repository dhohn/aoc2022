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


lines = list(map(lambda x: x.split(), lines))

def to_ord(p1, p2):
    p1 = ord(p1) - ord("A")
    p2 = ord(p2) - (ord("X") - ord("A")) - ord("A")
    return p1, p2

def playA(p1, p2):
    res = (p1 - p2) % 3

    if res == 0: # draw
        return 3
    elif res == 1: # lose
        return 0
    elif res == 2: # win
        return 6

def scoreA(p1, p2):
    return (p2 + 1) + playA(p1, p2)


def playB(p1, p2):
    res = p2
    
    if res == 0: # lose
        return (p1-1)%3 + 0
    elif res == 1: # draw
        return p1 + 3
    elif res == 2: # win
        return (p1+1)%3  + 6

def scoreB(p1, p2):
    return playB(p1, p2) + 1


def part1(lines=lines):
    score = sum(map(lambda p1p2: scoreA(*to_ord(*p1p2)), lines))
    return score

def part2(lines=lines):
    score = sum(map(lambda p1p2: scoreB(*to_ord(*p1p2)), lines))
    return score

# submit(part1(), part="a")
# submit(part2(), part="b")
