import numpy as np
from itertools import permutations
from gammas import solve_spin_conn, Gamma, eta
from kse import K_matrices_from_factors, defects_and_solution_dim

def ordered_components(Fdict):
    comps={}
    for key,val in Fdict.items():
        if abs(val)<1e-14: continue
        base=list(key)
        for perm in permutations(range(4)):
            inv=0
            for i in range(4):
                for j in range(i+1,4):
                    if perm[i]>perm[j]: inv+=1
            sgn=(-1)**inv
            comps[tuple(base[p] for p in perm)]=sgn*val
    return comps

def F_norm(Fdict, eta_full):
    comps=ordered_components(Fdict)
    total=0.0
    for inds,val in comps.items():
        # F^{abcd}
        prod=val
        for idx in inds: prod*=eta_full[idx,idx]  # inverse same diag
        total += val*prod
    return total

def M_tensor(Fdict, eta_full, n=11):
    comps=ordered_components(Fdict)
    M=np.zeros((n,n))
    # group by first index and tuple PQR
    for M_ in range(n):
        for N_ in range(n):
            s=0.0
            for (m,p,q,r),val in comps.items():
                if m!=M_: continue
                key=(N_,p,q,r)
                v2=comps.get(key,0.0)
                if v2==0: continue
                sign=eta_full[p,p]*eta_full[q,q]*eta_full[r,r]
                s += val*v2*sign
            M[M_,N_]=s
    return M

def kinetic_matrices_and_ricci(factors):
    # returns Kspin block diag? We'll build K total later; return Ric diag and Cfull
    eta_full=np.diag([-1.0]+[1.0]*10)
    Ric=np.zeros(11)
    Cfull={}
    for fac in factors:
        off=fac['off']; signs=fac['signs']; Cbase=fac['C']; A=fac['A']
        Cort={(a,b,c):A[a]/(A[b]*A[c])*v for (a,b,c),v in Cbase.items()}
        Om,Omup,Ric3=solve_spin_conn(np.diag(signs),Cort)
        for i in range(3): Ric[off+i]=Ric3[i,i]
        for (a,b,c),v in Cort.items(): Cfull[(off+a,off+b,off+c)]=v
    return Ric,Cfull,eta_full

def einstein_residual(factors,Fdict):
    Ric,Cfull,eta_full=kinetic_matrices_and_ricci(factors)
    F2=F_norm(Fdict,eta_full)
    M=M_tensor(Fdict,eta_full)
    RHS=(1/12)*(M - (1/12)*eta_full*F2)
    # expected Ric matrix diag; compare diagonal only (R_ab symmetric; should be 0 offdiag)
    return np.diag(Ric)-RHS, Ric, M, F2
