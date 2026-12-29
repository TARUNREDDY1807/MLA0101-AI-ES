"""Delivery robot for a hospital (MLA01, Assignment 1).

The robot keeps a note of what it has found out, plans a route with A*,
and plans again when something turns out to be wrong.
The map and all the numbers are made-up values for testing.
"""
import heapq, math

# where each point is on the map (x, y in metres)
POS = {"Pharmacy":(0,0),"J1":(20,0),"J2":(40,0),"J3":(20,15),"J4":(40,15),
       "LiftA":(60,0),"LiftB":(60,30),"UpA":(60,0),"UpB":(60,30),
       "Ward":(80,10),"ICU":(80,30),"Lab":(40,30)}
# corridors: (length in m, speed in m/s, risk from 0 to 1)
EDGES = {("Pharmacy","J1"):(20,1.0,0.1),("J1","J2"):(20,0.6,0.6),("J2","LiftA"):(20,1.0,0.2),
         ("J1","J3"):(15,1.0,0.1),("J3","J4"):(20,1.0,0.1),("J4","J2"):(15,1.0,0.1),
         ("J4","Lab"):(15,1.0,0.1),("J4","LiftB"):(25,1.0,0.1),
         ("UpA","Ward"):(23,0.8,0.3),("UpB","Ward"):(29,0.8,0.2),("UpB","ICU"):(20,0.6,0.4)}
LIFTS = {"A":("LiftA","UpA"),"B":("LiftB","UpB")}
RIDE = 20          # seconds inside the lift
WAIT_UP = 15       # normal wait for a lift
WAIT_DOWN = 180    # wait when the lift has a problem
VMAX = 1.0         # top speed of the robot, m/s
WEIGHTS = {"routine":(30.0,0.2), "urgent":(5.0,0.0)}  # (how much risk matters, how much energy matters)

def key(a,b): return frozenset((a,b))

class World:
    """What is really true. The robot cannot see this directly."""
    def __init__(self, blocked=(), lifts_down=()):
        self.blocked = {key(*e) for e in blocked}
        self.lifts_down = set(lifts_down)

class Belief:
    """What the robot currently thinks is true."""
    def __init__(self):
        self.blocked = set()
        self.p_up = {"A":0.9,"B":0.9}

def neighbours(n, belief):
    """Places reachable in one move, with time, risk and energy."""
    for (a,b),(d,v,r) in EDGES.items():
        if n in (a,b) and key(a,b) not in belief.blocked:
            m = b if n==a else a
            yield m, d/v, r, d*0.1, None
    for name,(lo,hi) in LIFTS.items():
        if n in (lo,hi):
            m = hi if n==lo else lo
            p = belief.p_up[name]
            if p > 0:
                t = RIDE + p*WAIT_UP + (1-p)*WAIT_DOWN   # average wait, since the lift may fail
                yield m, t, 0.2, 1.0, name

def heuristic(n, goal):
    # straight line at top speed, so it never guesses too high
    return math.dist(POS[n], POS[goal]) / VMAX

def astar(start, goal, belief, mode="routine", time_only=False):
    """Cheapest route. time_only=True ignores risk and energy."""
    wr, we = (0,0) if time_only else WEIGHTS[mode]
    frontier = [(heuristic(start,goal), 0.0, start, [start])]
    best = {start:0.0}
    while frontier:
        _, g, n, path = heapq.heappop(frontier)
        if n == goal: return path, g
        if g > best[n]: continue
        for m,t,r,e,_lift in neighbours(n, belief):
            ng = g + t + wr*r + we*e
            if ng < best.get(m, float("inf")):
                best[m] = ng
                heapq.heappush(frontier,(ng+heuristic(m,goal), ng, m, path+[m]))
    return None, float("inf")

def lift_of(a,b):
    for name,pair in LIFTS.items():
        if {a,b} == set(pair): return name

def travel_time(path):
    """Time for a route if every lift turns up as usual."""
    total = 0
    for a, b in zip(path, path[1:]):
        if lift_of(a, b):
            total += RIDE + WAIT_UP
        else:
            length, speed, _ = EDGES.get((a, b)) or EDGES[(b, a)]
            total += length / speed
    return total

def run(start, goal, world, mode="routine", deadline=200, kind="utility", log=None):
    """Simulate one delivery. kind: 'utility', 'shortest' (goal-based) or 'reflex'."""
    belief, pos, t, energy, risk = Belief(), start, 0.0, 0.0, 0.0
    trail, replans, plan = [start], 0, None
    say = log.append if log is not None else (lambda s: None)
    for step in range(30):
        if pos == goal: break
        if kind == "reflex": belief = Belief()      # forgets everything each step
        # look at the corridors next to us
        for (a,b) in EDGES:
            if pos in (a,b) and key(a,b) in world.blocked and key(a,b) not in belief.blocked:
                belief.blocked.add(key(a,b))
                say(f"t={t:.0f}s at {pos}: senses corridor {a}-{b} is blocked")
                plan = None
        if kind == "reflex":
            opts = list(neighbours(pos, belief))
            # just step towards whatever looks closest to the goal
            nxt = min(opts, key=lambda o: math.dist(POS[o[0]],POS[goal]))[0]
        else:
            if plan is None or len(plan) < 2:
                plan, c = astar(pos, goal, belief, mode, time_only=(kind=="shortest"))
                if plan is None:
                    say("No safe route: stop and call staff"); break
                replans += 1
                say(f"t={t:.0f}s at {pos}: plan {' > '.join(plan)} (cost {c:.1f})")
                eta = t + travel_time(plan)
                if eta > deadline:
                    say(f"WARNING: predicted arrival {eta:.0f}s misses the {deadline}s deadline, alert staff")
            nxt = plan[1]
        lift = lift_of(pos,nxt)
        if lift:
            if lift in world.lifts_down:
                t += 30; belief.p_up[lift] = 0.0; plan = None
                say(f"t={t:.0f}s: Lift {lift} did not arrive after 30s, marked unavailable")
                continue
            dt, r, e = RIDE+WAIT_UP, 0.2, 1.0
        else:
            d,v,r = EDGES.get((pos,nxt)) or EDGES[(nxt,pos)]
            dt, e = d/v, d*0.1
        t += dt; energy += e; risk += r
        pos = nxt; trail.append(pos)
        if plan: plan = plan[1:]
    ok = pos == goal
    late = max(0, t-deadline)
    score = (100 if ok and not late else 40 if ok else 0) - 10*risk - 0.5*energy - 0.5*late
    return {"score":round(score,1), "delivered":ok, "on_time":ok and t<=deadline, "time":round(t), "deadline":deadline,
            "risk":round(risk,1), "energy":round(energy,1), "replans":max(replans-1,0), "path":trail}
