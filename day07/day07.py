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


class Node:
    def __init__(self, name, parent=None, size=0):
        self.name = name
        self.parent = parent
        self.size = size
        self.children = []
    
    def isdir(self):
        if len(self.children) != 0:
            return True
        return False
    
    def isfile(self):
        return not self.isdir()
    
    def getsize(self):
        if self.isfile():
            return self.size
        else:
            return sum([c.getsize() for c in self.children])
    
    def cd(self, dirname):
        if dirname == "..":
            return self.parent
        child = [child for child in self.children if dirname == child.name]
        return child[0]
    
    def add(self, name, size=0):
        new_node = Node(name, parent=self, size=size)
        self.children += [new_node]
     
    def __repr__(self, x=0):
        if len(self.children):
            end = "\n"
        else:
            end = ""
        return f"{x*' '}{self.size} {self.name}" + end + "\n".join(child.__repr__(x+1) for child in self.children)
    
    def du(self, sizes=None):
        if sizes == None:
            sizes = {}
        if self.isdir():
            # NB non unique names
            sizes[self.getname()] = self.getsize()
        for child in self.children:
            child.du(sizes)
        return dict(sorted(sizes.items(), key=lambda item: item[1]))
    
    @classmethod
    def build_tree(cls, lines):
        current_node = cls("/", size="dir")
        root = current_node
        
        for line in lines[1:]:
            if line == "$ ls":
                pass
            elif line.startswith("$ cd"):
                dirname = line.split(" ")[2]
                current_node = current_node.cd(dirname)
            else: # ls output
                size_or_dir, name = line.split(" ")
                if size_or_dir != "dir":
                    size_or_dir = int(size_or_dir)
                current_node.add(name, size_or_dir)
                
        return root
    
    def getname(self):
        name = self.name
        parent = self.parent
        while parent != None:
            name = f"{parent.name}/{name}"
            parent = parent.parent
        return name


def part1(lines=lines):
    tree = Node.build_tree(lines)
    return sum(size for size in tree.du().values() if size <= 100_000)


def part2(lines=lines):
    tree = Node.build_tree(lines)
    free = 70_000_000 - tree.du()["/"]
    needed = 30_000_000 - free
    
    for size in sorted(tree.du().values()):
        if size >= needed:
            return size

# submit(part1(), part="a")
# submit(part2(), part="b")
