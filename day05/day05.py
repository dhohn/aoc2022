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
import queue
        
crates, instructions = map(lambda x: x.split("\n"), data.split("\n\n"))

listified_crates = [ [c[i:i+4].strip("[ ]") for i in range(0, len(crates[0]), 4)] for c in crates ]
np_crates = np.array(listified_crates).T

def prep_queues():
    qs = {i:queue.LifoQueue() for i in range(1,10)}
    
    for column in np_crates:
        column = column[::-1]
        for i_crate in range(1, len(column)):
            if len(column[i_crate]):
                qs[int(column[0])].put(column[i_crate])
    return qs

def part1(lines=lines):
    qs = prep_queues()
    
    for inst in instructions:
        move, from_c, to_c = map(int, inst.split()[1::2])
        for m in range(move):
            qs[to_c].put(qs[from_c].get())
    
    top = [q.get() for q in qs.values()]
    
    return "".join(top)

def part2(lines=lines):
    qs = prep_queues()
    
    for inst in instructions:
        move, from_c, to_c = map(int, inst.split()[1::2])
        tmp_lifo = queue.LifoQueue()
        for m in range(move):
            tmp_lifo.put(qs[from_c].get())
        while not tmp_lifo.empty():
            qs[to_c].put(tmp_lifo.get())
    
    top = [q.get() for q in qs.values()]
    
    return "".join(top)

# submit(part1(), part="a")
# submit(part2(), part="b")


