# Experiment 7 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp7():
    print("Hidden environment: room may contain an obstacle.")
    belief = {"clear":0.5,"obstacle":0.5}
    observation = input("Sensor observation (clear/obstacle/unknown): ").lower()
    if observation in belief: belief = {observation:1.0}
    show("Belief state", belief)
    print("Action:", "Move forward" if observation == "clear" else "Scan before moving")

if __name__ == "__main__":
    exp7()
