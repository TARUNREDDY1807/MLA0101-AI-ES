# Experiment 1 - Standalone Python IDLE program

from collections import deque
import heapq
import math
import random
import itertools

def show(title, value):
    print("\n" + title)
    print(value)

def exp1():
    temperature = float(input("Temperature: "))
    motion = input("Motion detected? (yes/no): ").lower()
    light = float(input("Light level (0-100): "))
    actions = []
    if temperature > 28: actions.append("Turn ON air conditioner")
    elif temperature < 18: actions.append("Turn ON heater")
    else: actions.append("Temperature is comfortable")
    if motion == "yes" and light < 40: actions.append("Turn ON lights")
    if motion == "no": actions.append("Activate energy-saving mode")
    show("Smart home actions", "\n".join(actions))

if __name__ == "__main__":
    exp1()
