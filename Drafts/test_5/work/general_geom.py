import numpy as np
from gammas import Gamma, eta
Gup=[eta[a,a]*Gamma[a] for a in range(11)]

def build_base_C():
    Csu={}
    for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
        Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
    Csl={}
    for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
        Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
    C={}
    for off,CC in [(0,Csl),(3,Csu),(6,Csu)]:
        for (a,b,c),v in CC.items(): C[(off+a,off+b,off+c)]=v
    return C

def orthonormalize(G):
    # LDL^T factorization without pivoting, G = L diag(D) L^T, continuous near diagonal
    n=G.shape[0]
    L=np.eye(n)
    D=np.zeros(n)
    for i in range(n):
        D[i]=G[i,i]-sum(L[i,k]**2*D[k] for k in range(i))
        for j in range(i+1,n):
            L[j,i]=(G[j,i]-sum(L[j,k]*L[i,k]*D[k] for k in range(i)))/D[i]
    # check signs match eta
    signs=np.sign(D)
    E=np.diag([1.0/np.sqrt(abs(D[i])) for i in range(n)])
    # M = L^{-T} E? Check M^T G M:
    # G=L D L^T. Let M=L^{-T} E -> M^T G M= E L^{-1} L D L^T L^{-T} E = E D E = diag(sign D)
    LinvT=np.linalg.inv(L).T
    M=LinvT@E
    Lmat=np.linalg.inv(M)
    return M,Lmat,signs

def transform_C(Cbase,M,L):
    # σ=M e? We defined e = L σ, σ = M e. Components: e^A=L^A_a σ^a; σ^a=M^a_A e^A.
    # de^A = L^A_a dσ^a; dσ^a=1/2 Cbase^a_bc σ^b∧σ^c =1/2 C^a_bc M^b_B M^c_C e^B∧e^C
    # so Corth[A,B,C]= L[A,a] Cbase[a,b,c] M[b,B] M[c,C]
    n=11
    Cort={}
    # vectorized loops
    for (a,b,c),v in Cbase.items():
        for A in range(n):
            if abs(L[A,a])<1e-14: continue
            for B in range(n):
                if abs(M[b,B])<1e-14: continue
                for Cc in range(n):
                    if abs(M[c,Cc])<1e-14: continue
                    val=L[A,a]*v*M[b,B]*M[c,Cc]
                    if abs(val)>1e-13:
                        key=(A,B,Cc)
                        # Need C^A_BC; our loops over original antisym pairs Cbase includes both orders b,c, so accumulate
                        Cort[key]=Cort.get(key,0.0)+val
    # Due loops include ordered pairs, value should be C^A_BC directly (since dσ=1/2 sum ordered). Cbase dict includes both (b,c),(c,b); for B,C ordered pairs, summing over both gives coefficient C^A_BC. Keep only B<C canonical? Our conventions use C.get((a,b,c)) with antisymmetric all ordered; we can store all; transform sum gives correct antisym.
    return Cort

def solve_spin_conn_general(C,metric, tol=1e-12):
    n=11
    # unknown w_{a b c} a<b
    idx={}; cnt=0
    for a in range(n):
        for b in range(a+1,n):
            for c in range(n):
                idx[(a,b,c)]=cnt; cnt+=1
    gi=np.linalg.inv(metric)
    # Build dense matrix rows n^3 x cnt ~1331x605
    A=np.zeros((n*n*n,cnt))
    rhs=np.zeros(n*n*n)
    def coeff_om(a,b,c):
        v=np.zeros(cnt)
        if a==b: return v
        if a<b: v[idx[(a,b,c)]]=1
        else: v[idx[(b,a,c)]]=-1
        return v
    row=0
    for a in range(n):
        for b in range(n):
            for c in range(n):
                v=np.zeros(cnt)
                for d in range(n):
                    if gi[a,d]!=0:
                        v += gi[a,d]*(coeff_om(d,b,c)-coeff_om(d,c,b))
                A[row]=v; rhs[row]=C.get((a,b,c),0.0); row+=1
    sol,res,rank,sv=np.linalg.lstsq(A,rhs,rcond=None)
    Om=np.zeros((n,n,n))
    for a in range(n):
        for b in range(n):
            if a==b: continue
            for c in range(n):
                if a<b: Om[a,b,c]=sol[idx[(a,b,c)]]
                else: Om[a,b,c]=-sol[idx[(b,a,c)]]
    # Omup=gi[a,d]Om[d,b,c]
    Omup=np.einsum('ad,dbc->abc',gi,Om)
    # curvature and Ricci
    # R^a_{b cd}
    # Precompute for c<d? compute Ricci R_bd=sum_a R^a_{b a d}; need Rup(a,b,a,d) with c=a,d=d possibly c,d any order in our formula valid all
    Ric=np.zeros((n,n))
    for b in range(n):
        for d in range(n):
            s=0.0
            for a in range(n):
                # R^a_{b a d}
                val=0.0
                for e in range(n):
                    val += Omup[a,b,e]*C.get((e,a,d),0.0)
                    val += Omup[a,e,a]*Omup[e,b,d]-Omup[a,e,d]*Omup[e,b,a]
                s+=val
            Ric[b,d]=s
    return Om,Omup,Ric

def spin_K_from_Om(Om):
    n=11
    K=[np.zeros((32,32),dtype=complex) for _ in range(n)]
    for c in range(n):
        M=np.zeros((32,32),dtype=complex)
        for a in range(n):
            for b in range(n):
                if a==b: continue
                if abs(Om[a,b,c])>1e-14:
                    M += (1/4)*Om[a,b,c]*(Gup[a]@Gup[b])
        K[c]=M
    return K
