# Experiment 2 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp2():
    a, b, target = map(int, input("Enter jug capacities A B and target: ").split())
    q = deque([((0, 0), [])]); seen = set()
    while q:
        (x, y), path = q.popleft()
        if (x, y) in seen: continue
        seen.add((x, y)); path = path + [(x, y)]
        if x == target or y == target:
            show("States (A, B)", path); return
        nxt = [(a,y),(x,b),(0,y),(x,0),
               (x-min(x,b-y), y+min(x,b-y)),
               (x+min(y,a-x), y-min(y,a-x))]
        for s in nxt:
            if s not in seen: q.append((s,path))
    print("No solution")

if __name__ == "__main__":
    exp2()
