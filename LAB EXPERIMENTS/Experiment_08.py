# Experiment 8 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp8():
    g={"A":[("B",2),("C",5)],"B":[("C",1),("D",4)],
       "C":[("D",1)],"D":[]}
    s,t=input("Start and goal (A-D): ").upper().split()
    pq=[(0,s,[s])]; best={}
    while pq:
        cost,v,path=heapq.heappop(pq)
        if v in best and best[v]<=cost: continue
        best[v]=cost
        if v==t: show("Minimum cost and path",(cost,path)); return
        for w,c in g.get(v,[]): heapq.heappush(pq,(cost+c,w,path+[w]))
    print("No path")

if __name__ == "__main__":
    exp8()
