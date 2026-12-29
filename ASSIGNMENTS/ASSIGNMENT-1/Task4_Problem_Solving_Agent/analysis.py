"""Route list, A* trace, risk-weight and lift-belief experiments quoted in Tasks 2 to 4."""
import heapq, agent
from agent import *

def routes(start,goal,b,path=None):
    path=path or [start]
    if path[-1]==goal: yield path; return
    for m,*_ in neighbours(path[-1],b):
        if m not in path: yield from routes(start,goal,b,path+[m])

def stats(p):
    t=r=e=0
    for a,b in zip(p,p[1:]):
        if lift_of(a,b): t+=RIDE+WAIT_UP; r+=0.2; e+=1
        else:
            d,v,rk=EDGES.get((a,b)) or EDGES[(b,a)]; t+=d/v; r+=rk; e+=d*0.1
    return round(t,1),round(r,1),round(e,1),round(100-10*r-0.5*e,1)

def trace(start,goal,use_h=True,mode="routine"):
    wr,we=WEIGHTS[mode]; b=Belief()
    h=(lambda n:heuristic(n,goal)) if use_h else (lambda n:0)
    f=[(h(start),0,start,[start])]; best={start:0}; rows=[]
    while f:
        fv,g,n,path=heapq.heappop(f)
        if g>best[n]: continue
        rows.append((len(rows)+1,n,round(g,1),round(h(n),1),round(fv,1)))
        if n==goal: return rows,path,round(g,1)
        for m,t,r,e,_ in neighbours(n,b):
            ng=g+t+wr*r+we*e
            if ng<best.get(m,1e18):
                best[m]=ng; heapq.heappush(f,(ng+h(m),ng,m,path+[m]))

if __name__=="__main__":
    for p in routes("Pharmacy","Ward",Belief()): print("ROUTE",stats(p),">".join(p))
    a=trace("Pharmacy","Ward"); u=trace("Pharmacy","Ward",False)
    print("ASTAR",a); print("UCS",len(u[0]),u[1],u[2])
    for wr in (0,5,10,15,20,30,50,80):
        agent.WEIGHTS["x"]=(wr,0.2); p,c=astar("Pharmacy","Ward",Belief(),"x"); print("WR",wr,stats(p),">".join(p))
    for pa in (0.9,0.7,0.5,0.3,0.1):
        for pb in (0.9,):
            b=Belief(); b.p_up={"A":pa,"B":pb}; p,c=astar("Pharmacy","Ward",b); print("PA",pa,round(c,1),">".join(p))
            b=Belief(); b.p_up={"A":0.9,"B":pa}; p,c=astar("Pharmacy","Ward",b); print("PB",pa,round(c,1),">".join(p))
