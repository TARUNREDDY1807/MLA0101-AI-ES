# MLA01 - Artificial Intelligence and Expert Systems
# Experiment 9 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp9():
    graph={"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
    h={"A":5,"B":3,"C":2,"D":4,"E":1,"F":0}
    s=input("Start node (A-F): ").upper(); goal="F"
    pq=[(h[s],s,[s])]; seen=set()
    while pq:
        _,v,p=heapq.heappop(pq)
        if v==goal: show("Greedy path",p); return
        if v in seen: continue
        seen.add(v)
        for w in graph.get(v,[]): heapq.heappush(pq,(h[w],w,p+[w]))
    print("No path")

if __name__ == "__main__":
    exp9()
