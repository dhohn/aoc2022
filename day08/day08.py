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

def part1(lines=lines):
    trees = np.array( [ list(map(int, list(line))) for line in lines] )
    
    sum_visible = 0
    for x, y in np.ndindex(trees.shape):
        tree = trees[x, y]
        # look right
        visible_right = not np.any(trees[x+1:,y] >= tree)
        # look left
        visible_left = not np.any(trees[:x,y] >= tree)
        # look up
        visible_up = not np.any(trees[x,y+1:] >= tree)
        # look down
        visible_down = not np.any(trees[x,:y] >= tree)
        
        visible = visible_right or visible_left or visible_up or visible_down
        sum_visible += int(visible)
    
    return sum_visible

def part2(lines=lines):
    trees = np.array( [ list(map(int, list(line))) for line in lines] )
    
    trees[0] = 10
    trees[98] = 10
    trees[...,0] = 10
    trees[...,98] = 10
    
    all_scores = []
    for x, y in np.ndindex(trees.shape):
        tree = trees[x, y]
        scores = []
        # look right
        scores += [np.argwhere(trees[x+1:,y] >= tree) + 1]
        # look left
        scores += [np.argwhere(trees[:x,y][::-1] >= tree) + 1]
        # look up
        scores += [np.argwhere(trees[x,y+1:] >= tree) + 1]
        # look down
        scores += [np.argwhere(trees[x,:y][::-1] >= tree) + 1]
        
        this_score = np.product( [score[0] if len(score) else [0] for score in scores] )
        all_scores += [this_score]
    
    return max(all_scores)

submit(part1(), part="a")
submit(part2(), part="b")
