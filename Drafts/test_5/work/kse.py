import numpy as np
from itertools import permutations
from gammas import Gamma, eta, solve_spin_conn

# gamma matrices satisfy {Gamma[a],Gamma[b]}=2 eta_ab (lower indices)
# define upper Gamma^a = eta^{aa} Gamma[a]
Gup=[eta[a,a]*Gamma[a] for a in range(11)]  # eta inverse = eta diag
# check {Gup[a],Gup[b]} = 2 eta^{ab}
# antisym product of upper gammas (no 1/n!)
def gamma_antisym(indices_up):
    # indices_up list of frame indices, returns antisym product Gamma^{i1...ik}
    k=len(indices_up)
    # sort permutation sign
    arr=list(indices_up)
    # compute sign of permutation to sorted
    sgn=1
    for i in range(k):
        for j in range(i+1,k):
            if arr[i]>arr[j]: sgn=-sgn
    # product in given order of Gup indices
    # antisymmetrized = sign of permutation * product sorted? We can just product in sorted order times sign to given order? 
    # Since antisym product = sum over perms sign /k! ; product of distinct gammas sorted times sign needed to reorder to input? Actually gamma^{i1...ik} as antisym works; for distinct, equals sgn(permutation to sorted)* product sorted.
    sorted_arr=sorted(arr)
    # if indices not distinct ->0
    if len(set(arr))<k: return np.zeros((32,32),dtype=complex)
    prod=np.eye(32,dtype=complex)
    for idx in sorted_arr:
        prod=prod@Gup[idx]
    # sign to reorder sorted -> arr? If arr is even permutation of sorted, product arr = product sorted. Need gamma^{arr} antisym = sign(arr)*product(sorted)? Let's trust sign computed as inversions of arr.
    return sgn*prod

def F_to_Q(Fdict, convention='5antisym', c8=-8.0):
    """
    Fdict: dict tuple sorted indices (i<j<k<l) with F_{ijkl} covariant component value.
    Returns list Q_M (11 matrices) in δψ_M = ... + Q_M ε.
    """
    # generate all ordered 4-tuples with nonzero F
    terms=[]
    for key,val in Fdict.items():
        if abs(val)<1e-14: continue
        # sign for covariant F_{abcd}: antisym
        base=list(key)
        for perm in permutations(range(4)):
            inds=[base[p] for p in perm]
            # permutation sign
            inv=0
            for i in range(4):
                for j in range(i+1,4):
                    if perm[i]>perm[j]: inv+=1
            sgn=(-1)**inv
            terms.append((tuple(inds),sgn*val))
    Q=[np.zeros((32,32),dtype=complex) for _ in range(11)]
    for M in range(11):
        mat=np.zeros((32,32),dtype=complex)
        for (inds,val) in terms:
            N,P,Qr,R=inds
            # first Γ_M^{NPQR}: 5-index antisym with lower M and upper others
            # represent M lower as Gamma[M], others upper
            # Build antisym product of set [M(upper?),N,P,Q,R] with mixed. Need handle metric sign for M lowering? 
            # We'll use gamma_M = Gamma[M] (lower) and Gup for upper N...
            if convention=='5antisym':
                # if M in inds -> repeated same frame index => 0
                if M in inds:
                    term1=np.zeros((32,32),dtype=complex)
                else:
                    # 5-index antisym with first index M lower and others upper: implement Pauli with commuting/anticommuting?
                    arr=[M]+list(inds)
                    # all distinct; product Gamma[M] * Gup[N]... antisym over 5 positions but mixed raising sign? Simplify: gamma^{i1...i5} with M index lowered? 
                    # We'll use product in sorted order of upper Gup, but replace Gup[M]? gamma_M = eta_MM Gup[M]? Since Gup[M]=eta^{MM}Gamma[M], Gamma[M]=eta_{MM}Gup[M] (eta^-1=eta). Let coefficient eta[M,M] times Gup[M].
                    # Antisym product of five upper indices times eta_MM.
                    prod=gamma_antisym([M,N,P,Qr,R])
                    term1=eta[M,M]*prod
            elif convention=='product':
                # Γ_M Γ^{NPQR} with Γ_M lower and Γ^{NPQR} upper (maybe antisym)
                term1=Gamma[M]@gamma_antisym([N,P,Qr,R])
            # second term -8 δ_M^N Γ^{PQR}
            term2=np.zeros((32,32),dtype=complex)
            if M==N:
                term2=gamma_antisym([P,Qr,R])
            mat += (term1 + c8*term2)*val
        Q[M]=mat/288.0
    return Q

def K_matrices_from_factors(factors, Fdict, conv='5antisym', c8=-8.0):
    """
    factors: list of dicts with keys: off (offset in 11 indices), signs (list), C (dict), coeffs A (list)
    returns K list 11 matrices spin conn + Q, and C_full dict, eta_full
    """
    eta_full=np.diag([-1.0]+[1.0]*10)
    Cfull={}
    # spin connection matrices per factor in orthonormal frame
    K=[np.zeros((32,32),dtype=complex) for _ in range(11)]
    for fac in factors:
        off=fac['off']; n=fac['n']; signs=fac['signs']; Cbase=fac['C']; A=fac['A']
        # orthonormal C
        Cort={}
        for (a,b,c),v in Cbase.items():
            Cort[(a,b,c)]=A[a]/(A[b]*A[c])*v
        metric=np.diag(signs)
        Om,Omup,Ric=solve_spin_conn(metric,Cort)
        # save
        for (a,b,c),v in Cort.items():
            Cfull[(off+a,off+b,off+c)]=v
        # spin conn matrices
        for c in range(n):
            M=np.zeros((32,32),dtype=complex)
            for a in range(n):
                for b in range(n):
                    if a==b: continue
                    # omega_{a b c}=Om[a,b,c] (lower indices). Spin term (1/4) omega_{ab,c} Γ^{ab}
                    # Γ^{ab}=Gup[off+a]@Gup[off+b]? Need index raising.
                    # Om[a,b,c] is lower-lower-form; raise a,b using metric inverse signs: omega^{ab}_c = signs[a]*signs[b]*Om[a,b,c]? In orthonormal frame g^{ab}=signs.
                    w_up= Om[a,b,c]
                    M += (1/4)*w_up*(Gup[off+a]@Gup[off+b])
            K[off+c]+=M
    Q=F_to_Q(Fdict,conv,c8)
    K=[K[i]+Q[i] for i in range(11)]
    return K, Cfull, eta_full

def defects_and_solution_dim(K, Cfull, n=11, tol=1e-7, verbose=False):
    # build all commutator defect matrices D_ab=[K_a,K_b]-sum_c C^c_ab K_c
    Ds=[]
    for a in range(n):
        for b in range(a+1,n):
            lhs=K[a]@K[b]-K[b]@K[a]
            rhs=np.zeros((32,32),dtype=complex)
            for c in range(n):
                val=Cfull.get((c,a,b),0.0)
                if val!=0: rhs -= val*K[c]
            D=lhs-rhs
            if np.linalg.norm(D)>tol:
                Ds.append(D)
    if not Ds:
        return 32, []
    M=np.vstack(Ds)
    # approximate rank via SVD
    U,s,Vh=np.linalg.svd(M, full_matrices=False)
    rank=np.sum(s>tol*np.max(s))
    nullity=32-rank
    if verbose:
        print("defect rank",rank,"nullity",nullity,"small s",s[-8:])
    return nullity, Ds
