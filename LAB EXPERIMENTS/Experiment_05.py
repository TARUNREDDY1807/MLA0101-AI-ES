# Experiment 5 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp5():
    graph = {"A":["B","C"],"B":["A","D","E"],"C":["A","F"],
             "D":["B"],"E":["B","F"],"F":["C","E"]}
    s, g = input("Start and goal: ").upper().split()
    q = deque([[s]]); seen = {s}
    while q:
        p = q.popleft()
        if p[-1] == g: show("BFS path", p); return
        for v in graph.get(p[-1], []):
            if v not in seen: seen.add(v); q.append(p+[v])
    print("No path")

if __name__ == "__main__":
    exp5()
