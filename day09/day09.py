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

def simulate_rope(rope_length=2):
    rope = [np.zeros(2, dtype='int') for _ in range(rope_length)]
    
    directions = {}
    directions["R"] = np.array([0,1])
    directions["L"] = np.array([0,-1])
    directions["U"] = np.array([1,0])
    directions["D"] = np.array([-1,0])
    
    def distance(a, b):
        return np.max(np.abs(a-b))
    
    visited = [rope[-1].copy()]
    
    for line in lines:
        direction, n = line.split()
        for _ in range(int(n)):
            rope[0] += directions[direction]
            for i in range(1, rope_length):
                if distance(rope[i-1], rope[i]) > 1:
                    diff = np.clip(rope[i-1]-rope[i], -1, 1)
                    rope[i] += diff
                    visited += [rope[-1].copy()]

    return len(set(map(tuple, visited)))

def part1(lines=lines):
    return simulate_rope(2)

def part2(lines=lines):
    return simulate_rope(10)

# submit(part1(), part="a")
# submit(part2(), part="b")
