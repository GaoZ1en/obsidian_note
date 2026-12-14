import numpy as np
from itertools import permutations

def invert_diag(eta):
    return np.diag([1.0/x for x in np.diag(eta)])

def F_norm(Fdict, eta_full):
    # F^2 = sum_{abcd} F_{abcd} F^{abcd}
    total=0.0
    for key,val in Fdict.items():
        base=list(key)
        for perm in permutations(range(4)):
            inv=0
            for i in range(4):
                for j in range(i+1,4):
                    if perm[i]>perm[j]: inv+=1
            sgn=(-1)**inv
            inds=[base[p] for p in perm]
            prod=sgn*val
            # raise all four
            for idx in inds:
                prod *= eta_full[idx,idx]  # inverse same
            total += (sgn*val)*prod
    return total

def M_tensor(Fdict, eta_full, n=11):
    # M_{MN}=sum_{PQR} F_{M PQR} F_N^{PQR}
    M=np.zeros((n,n))
    # build list of ordered components
    comps={}
    for key,val in Fdict.items():
        base=list(key)
        for perm in permutations(range(4)):
            inv=0
            for i in range(4):
                for j in range(i+1,4):
                    if perm[i]>perm[j]: inv+=1
            sgn=(-1)**inv
            comps[tuple(base[p] for p in perm)]=sgn*val
    for M_ in range(n):
        for N_ in range(n):
            s=0.0
            for (m,p,q,r),val in comps.items():
                if m!=M_: continue
                # need F_N^{PQR}; if N_ not? F_{N PQR raised via eta}; find comps with N
                key=(N_,p,q,r)
                if key in comps:
                    v2=comps[key]
                    sign=eta_full[p,p]*eta_full[q,q]*eta_full[r,r]
                    s += val*v2*sign
            M[M_,N_]=s
    return M

def Einstein_residual(Ric_diag, Fdict, eta_full):
    # Ric should be diagonal in orthonormal frame
    F2=F_norm(Fdict,eta_full)
    M=M_tensor(Fdict,eta_full)
    RHS=(1/12)*(M - (1/12)*np.diag(np.diag(eta_full))*F2) # g_MN F2, eta diag
    # careful M includes only diagonal? compare
    return np.diag(Ric_diag)-RHS
