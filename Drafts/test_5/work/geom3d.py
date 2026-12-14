from sage.all import *

def geom3d(metric, C):
    n=3
    gi = metric.inverse()
    ws = {}
    idx=0
    for a in range(n):
        for b in range(a+1,n):
            for c in range(n):
                ws[(a,b,c)] = SR.var('w%d'%idx); idx+=1
    def om(a,b,c):
        if a==b: return SR(0)
        if a<b: return ws[(a,b,c)]
        return -ws[(b,a,c)]
    def om_up(a,b,c):
        return sum(gi[a,d]*om(d,b,c) for d in range(n))
    eqs=[]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                eqs.append(om_up(a,b,c)-om_up(a,c,b)-C.get((a,b,c),0))
    sol = solve(eqs, list(ws.values()), solution_dict=True)
    sol=sol[0]
    Om = lambda a,b,c: om(a,b,c).subs(sol)
    Omup = lambda a,b,c: om_up(a,b,c).subs(sol)
    def Rup(a,b,c,d):
        val=sum(Omup(a,b,e)*C.get((e,c,d),0) for e in range(n))
        val += sum(Omup(a,e,c)*Omup(e,b,d)-Omup(a,e,d)*Omup(e,b,c) for e in range(n))
        return val
    Ric = matrix(SR, n, n, lambda b,d: sum(Rup(a,b,a,d) for a in range(n)))
    return Ric

if __name__=='__main__':
    aa=var('aa')
    Csu={}
    for (ia,ib,ic,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
        Csu[(ia,ib,ic)]=v; Csu[(ia,ic,ib)]=-v
    Gsu=diagonal_matrix(SR,[aa**2,aa**2,aa**2])
    print("SU2 round a=1/2 Ricci:")
    print(geom3d(Gsu,Csu).subs(aa=1/2))
    Csl={}
    for (ia,ib,ic,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
        Csl[(ia,ib,ic)]=v; Csl[(ia,ic,ib)]=-v
    Gsl=diagonal_matrix(SR,[-aa**2,aa**2,aa**2])
    print("SL2 metric diag(-a2,a2,a2) Ricci:")
    print(geom3d(Gsl,Csl))
