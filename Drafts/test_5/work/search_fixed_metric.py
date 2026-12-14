import sys,itertools
sys.path.append('work')
import numpy as np
from itertools import combinations
from forms import build_d_operator, nullspace
from check_solution import kinetic_matrices_and_ricci, M_tensor, F_norm
from maxwell import d_matrix, star_matrix, wedge_square_matrix
from scipy.optimize import least_squares
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
def weight(tup):
    w1=sum(1 if i==3 else -1 if i==4 else 0 for i in tup)
    w2=sum(1 if i==6 else -1 if i==7 else 0 for i in tup)
    return (w1,w2)
def build_closed_U1(factors):
    Ric,Cfull,eta=kinetic_matrices_and_ricci(factors)
    D,basis,bn=build_d_operator(Cfull,11,4)
    keep=[j for j,f in enumerate(basis) if weight(f)==(0,0)]
    w5=[i for i,f in enumerate(bn) if weight(f)==(0,0)]
    D5=D[:,keep][w5,:]
    ns,rank=nullspace(D5)
    # convert to sorted 4-form vectors (330)
    B4=list(combinations(range(11),4)); idx={t:i for i,t in enumerate(B4)}
    Vsorted=np.zeros((len(B4),ns.shape[1]))
    for jj,j in enumerate(keep):
        t=basis[j]
        Vsorted[idx[t],:]=ns[jj,:]
    return Vsorted,Cfull,Ric,eta

def setup_residual(Vsorted,Cfull,Ric,eta):
    N=Vsorted.shape[1]
    # ordered matrix from sorted: generate all perms
    keys=[]; Vord=[]
    rows={}
    for si,tup in enumerate(combinations(range(11),4)):
        # only rows with nonzero vector? include all
        for perm in itertools.permutations(range(4)):
            inv=sum(1 for i in range(4) for j in range(i+1,4) if perm[i]>perm[j])
            sgn=(-1)**inv
            key=tuple(tup[p] for p in perm)
            rows[key]=sgn*Vsorted[si,:]
    # build Qs for M
    Qs={}
    for M in range(11):
        for Nn in range(11):
            Q=np.zeros((N,N))
            for key,v in rows.items():
                m,p,q,r=key
                if m!=M: continue
                key2=(Nn,p,q,r)
                if key2 in rows:
                    sign=eta[p,p]*eta[q,q]*eta[r,r]
                    Q += sign*np.outer(v,rows[key2])
            Qs[(M,Nn)]=Q
    QF2=np.zeros((N,N))
    for key,v in rows.items():
        m,p,q,r=key; sign=eta[m,m]*eta[p,p]*eta[q,q]*eta[r,r]
        QF2+=sign*np.outer(v,v)
    D78=d_matrix(Cfull,7); S7=star_matrix(4,11)
    Lin=D78@S7@Vsorted
    pairs,n8=wedge_square_matrix()
    Qff={}
    for r,i1,i2,sgn in pairs:
        if r not in Qff: Qff[r]=np.zeros((N,N))
        Qff[r]+=sgn*np.outer(Vsorted[i1],Vsorted[i2])
    nz_lin=[i for i in range(Lin.shape[0]) if np.linalg.norm(Lin[i])>1e-11]
    nz_ff=[r for r in Qff if np.linalg.norm(Qff[r])>1e-11]
    max_rows=sorted(set(nz_lin)|set(nz_ff))
    Qff_arr=np.array([Qff.get(r,np.zeros((N,N))) for r in max_rows])
    Lin_sel=Lin[max_rows]
    offdiag=[(i,j) for i in range(11) for j in range(i+1,11)]
    def res(c):
        M=np.zeros((11,11))
        for M_ in range(11):
            for Nn in range(11): M[M_,Nn]=c@Qs[(M_,Nn)]@c
        F2=c@QF2@c
        RHS=(1/12)*(M-(1/12)*eta*F2)
        out=[Ric[i]-RHS[i,i] for i in range(11)]+[-RHS[i,j] for i,j in offdiag]
        out+=list(Lin_sel@c + 0.5*np.einsum('kij,i,j->k',Qff_arr,c,c))
        return np.array(out)
    return res,N

if __name__=='__main__':
    # fixed metric examples
    l=1.0
    for (xh,xad,ytype) in [(1.2,1.0,'space')]:
        rp=2**.5;rm=2**.5
        # A order: for sphere base a=r/2, fiber b=x*a. Keep labels: sphere disting axis index2 (third)
        Aplus=[rp/2,rp/2,xh*rp/2]
        Aminus=[rm/2,rm/2,xh*rm/2]
        if ytype=='space':
            A0=[l/2,l/2,xad*l/2]  # disting index2
            signs0=[-1,1,1]
        else:
            A0=[xad*l/2,l/2,l/2]
        factors=[dict(off=0,n=3,signs=signs0,C=Csl,A=A0),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=Aplus),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=Aminus)]
        Vs,Cfull,Ric,eta=build_closed_U1(factors)
        N=Vs.shape[1]
        res,N=setup_residual(Vs,Cfull,Ric,eta)
        np.random.seed(0)
        best=1e9; bestnorm=0; bestc=None
        for tr in range(2):
            c0=np.random.randn(N)*2
            sol=least_squares(res,c0,method='lm',max_nfev=300,ftol=1e-12,xtol=1e-12)
            rn=np.linalg.norm(res(sol.x))
            if rn<best: best=rn;bestnorm=np.linalg.norm(sol.x);bestc=sol.x
        print("xh,xad,type",xh,xad,ytype,"N",N,"bestres",best,"norm c",bestnorm)
