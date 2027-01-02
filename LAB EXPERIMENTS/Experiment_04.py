# Experiment 4 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp4():
    n = int(input("Number of disks: "))
    def hanoi(k, source, auxiliary, destination):
        if k == 1:
            print("Move disk 1 from", source, "to", destination); return
        hanoi(k-1, source, destination, auxiliary)
        print("Move disk", k, "from", source, "to", destination)
        hanoi(k-1, auxiliary, source, destination)
    hanoi(n, "A", "B", "C")

if __name__ == "__main__":
    exp4()
