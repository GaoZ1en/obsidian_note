import sys; sys.path.append('work')
import numpy as np,itertools
from check_solution import kinetic_matrices_and_ricci
from maxwell import d_matrix,star_matrix,wedge_square_matrix
from itertools import combinations
from scipy.optimize import least_squares
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
def omega(off,axis):
    idx=[off+i for i in range(3)]; rem=[x for i,x in enumerate(idx) if i!=axis]; return tuple(rem)
def make_forms(axis0,axisp,axism):
    forms=[]
    for off in [0,3,6]:
        for t in [9,10]: forms.append(tuple(sorted([off,off+1,off+2,t])))
    pairs=[(0,3,axis0,axisp),(0,6,axis0,axism),(3,6,axisp,axism)]
    for A,B,ia,ib in pairs: forms.append(tuple(sorted(list(omega(A,ia))+list(omega(B,ib)))))
    for off,ia in [(0,axis0),(3,axisp),(6,axism)]: forms.append(tuple(sorted(list(omega(off,ia))+[9,10])))
    return forms
def setup(factors,forms):
    Ric,Cfull,eta=kinetic_matrices_and_ricci(factors)
    N=len(forms)
    B4=list(combinations(range(11),4)); sid={t:i for i,t in enumerate(B4)}
    Vs=np.zeros((len(B4),N))
    for j,f in enumerate(forms): Vs[sid[f],j]=1.0
    # ordered rows
    rows={}
    for si,tup in enumerate(B4):
        v=Vs[si]
        if np.linalg.norm(v)==0: continue
        for perm in itertools.permutations(range(4)):
            inv=sum(1 for i in range(4) for j in range(i+1,4) if perm[i]>perm[j])
            key=tuple(tup[p] for p in perm)
            rows[key]=(-1)**inv*v
    Qs={}
    for M in range(11):
        for Nn in range(11):
            Q=np.zeros((N,N))
            for key,v in rows.items():
                m,p,q,r=key
                if m!=M: continue
                k2=(Nn,p,q,r)
                if k2 in rows:
                    Q += eta[p,p]*eta[q,q]*eta[r,r]*np.outer(v,rows[k2])
            Qs[(M,Nn)]=Q
    QF2=np.zeros((N,N))
    for key,v in rows.items():
        m,p,q,r=key; QF2+=eta[m,m]*eta[p,p]*eta[q,q]*eta[r,r]*np.outer(v,v)
    D78=d_matrix(Cfull,7); S7=star_matrix(4,11); Lin=D78@S7@Vs
    pairs,n8=wedge_square_matrix(); Qff={}
    for r,i1,i2,sgn in pairs:
        if r not in Qff: Qff[r]=np.zeros((N,N))
        Qff[r]+=sgn*np.outer(Vs[i1],Vs[i2])
    nz_lin=[i for i in range(Lin.shape[0]) if np.linalg.norm(Lin[i])>1e-11]
    nz_ff=[r for r in Qff if np.linalg.norm(Qff[r])>1e-11]
    max_rows=sorted(set(nz_lin)|set(nz_ff))
    Qff_arr=np.array([Qff.get(r,np.zeros((N,N))) for r in max_rows]); Lin_sel=Lin[max_rows]
    offdiag=[(i,j) for i in range(11) for j in range(i+1,11)]
    def res(c):
        M=np.zeros((11,11))
        for M_ in range(11):
            for Nn in range(11): M[M_,Nn]=c@Qs[(M_,Nn)]@c
        F2=c@QF2@c; RHS=(1/12)*(M-(1/12)*eta*F2)
        out=[Ric[i]-RHS[i,i] for i in range(11)]+[-RHS[i,j] for i,j in offdiag]
        out+=list(Lin_sel@c + 0.5*np.einsum('kij,i,j->k',Qff_arr,c,c))
        return np.array(out)
    return res,N,Ric,Cfull
if __name__=='__main__':
    l=1.0;rp=rm=2**.5
    for (xh,xad,ytype) in [(1.2,1.0,'space'),(1.2,1.2,'space'),(1.0,1.2,'space'),(1.0,1.2,'time'),(1.2,1.0,'time')]:
        Aplus=[rp/2,rp/2,xh*rp/2];Aminus=[rm/2,rm/2,xh*rm/2]
        if ytype=='space': A0=[l/2,l/2,xad*l/2];s0=[-1,1,1]
        else: A0=[xad*l/2,l/2,l/2];s0=[-1,1,1]
        factors=[dict(off=0,n=3,signs=s0,C=Csl,A=A0),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=Aplus),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=Aminus)]
        axis0=2 if ytype=='space' else 0
        forms=make_forms(axis0,2,2)
        res,N,Ric,Cfull=setup(factors,forms)
        best=1e9
        for tr in range(30):
            c0=np.random.randn(N)*2
            sol=least_squares(res,c0,method='lm',max_nfev=1000,ftol=1e-10,xtol=1e-10)
            rn=np.linalg.norm(res(sol.x))
            if rn<best: best=rn;bn=np.linalg.norm(sol.x);bc=sol.x
        print(xh,xad,ytype,"res",best,"normc",bn,"c",np.round(bc,3) if best<1e-4 else "")
