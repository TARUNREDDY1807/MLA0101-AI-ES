# MLA01 - Artificial Intelligence and Expert Systems
# Experiment 10 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp10():
    graph={"A":[("B",1),("C",4)],"B":[("D",5),("E",2)],
           "C":[("E",1)],"D":[("F",2)],"E":[("F",3)],"F":[]}
    h={"A":6,"B":5,"C":4,"D":2,"E":3,"F":0}
    s,t=input("Start and goal (A-F): ").upper().split()
    pq=[(h[s],0,s,[s])]; best={}
    while pq:
        f,c,v,p=heapq.heappop(pq)
        if v==t: show("A* cost and path",(c,p)); return
        if v in best and best[v]<=c: continue
        best[v]=c
        for w,k in graph.get(v,[]): heapq.heappush(pq,(c+k+h[w],c+k,w,p+[w]))
    print("No path")

if __name__ == "__main__":
    exp10()
