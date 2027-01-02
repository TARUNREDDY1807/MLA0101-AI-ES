# Experiment 6 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp6():
    graph = {"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
    start = input("Start node (A-F): ").upper()
    stack=[start]; seen=[]
    while stack:
        v=stack.pop()
        if v not in seen:
            seen.append(v); stack.extend(reversed(graph.get(v,[])))
    show("DFS order", seen)

if __name__ == "__main__":
    exp6()
