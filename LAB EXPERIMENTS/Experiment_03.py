# Experiment 3 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp3():
    print("Monkey starts at door, box at window, bananas at centre.")
    show("Action sequence", ["Move to box", "Push box under bananas",
                             "Climb onto box", "Grab bananas"])

if __name__ == "__main__":
    exp3()
