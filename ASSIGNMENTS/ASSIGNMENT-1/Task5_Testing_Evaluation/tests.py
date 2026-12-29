import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "Task4_Problem_Solving_Agent"))
from agent import *
CASES = [
 ("T1 Normal operation", "Pharmacy","Ward", dict(), "routine", 200),
 ("T2 Blocked corridor J3-J4", "Pharmacy","Ward", dict(blocked=[("J3","J4")]), "routine", 220),
 ("T3 Urgent delivery", "Pharmacy","Ward", dict(), "urgent", 145),
 ("T3b Urgent, tight deadline", "Pharmacy","Ward", dict(), "urgent", 130),
 ("T4 Lift B out of service", "Pharmacy","Ward", dict(lifts_down=["B"]), "routine", 240),
]
for name,s,g,w,mode,dl in CASES:
    for kind in ("reflex","shortest","utility"):
        log=[]
        res = run(s,g,World(**w),mode,dl,kind,log)
        if kind=="reflex": res["path"]=res["path"][:8]
        print(name,"|",kind,"|",res)
        if kind=="utility": print("   "+"\n   ".join(log))
