"""Task 3: compare simple reflex, model-based reflex, goal-based and utility-based agents."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "Task4_Problem_Solving_Agent"))
from agent import POS, World, Belief, neighbours, lift_of, run

def model_based_reflex(start, goal, world, max_steps=30):
    """Rules plus memory (failed lifts, blocked corridors, visit counts). No look-ahead search."""
    belief, pos, visits, path = Belief(), start, {}, [start]
    for _ in range(max_steps):
        if pos == goal:
            return True, path
        visits[pos] = visits.get(pos, 0) + 1
        for e in world.blocked:
            if pos in e:
                belief.blocked.add(e)
        options = list(neighbours(pos, belief))
        if not options:
            break
        # rule: least visited neighbour first, then closest to the goal
        nxt = min(options, key=lambda o: (visits.get(o[0], 0), math.dist(POS[o[0]], POS[goal])))[0]
        lift = lift_of(pos, nxt)
        if lift and lift in world.lifts_down:
            belief.p_up[lift] = 0.0
            continue
        pos = nxt
        path.append(pos)
    return pos == goal, path

SITUATIONS = [
 ("Blocked corridor J3-J4", dict(blocked=[("J3","J4")]), "routine", 220),
 ("Lift A unavailable", dict(lifts_down=["A"]), "routine", 240),
 ("Urgent request", {}, "urgent", 145),
]

if __name__ == "__main__":
    for name, cond, mode, deadline in SITUATIONS:
        print(f"\n== {name} ==")
        for kind, label in (("reflex","Simple reflex"), ("shortest","Goal-based"), ("utility","Utility-based")):
            log = []
            r = run("Pharmacy", "Ward", World(**cond), mode, deadline, kind, log)
            print(f"{label:20} delivered={r['delivered']} time={r['time']}s risk={r['risk']}")
            if kind == "utility":
                print("   " + "\n   ".join(log))
        ok, path = model_based_reflex("Pharmacy", "Ward", World(**cond))
        print(f"{'Model-based reflex':20} delivered={ok} path={' > '.join(path)}")
