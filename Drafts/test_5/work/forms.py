import numpy as np
from itertools import combinations

def wedge_sign(seq):
    # sign of permutation to sorted; seq list distinct
    inv=0
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if seq[i]>seq[j]: inv+=1
    return (-1)**inv

def build_d_operator(C,n=11,k=4):
    # basis k-forms sorted tuples; d maps to (k+1)-forms
    basis=list(combinations(range(n),k))
    basis_next=list(combinations(range(n),k+1))
    idx_next={t:i for i,t in enumerate(basis_next)}
    D=np.zeros((len(basis_next),len(basis)),dtype=float)
    for j,form in enumerate(basis):
        # d of e^{a1}∧...∧e^{ak}
        for pos,a in enumerate(form):
            # d e^a =1/2 sum_{b,c} C[a,b,c] e^b∧e^c = sum_{b<c} C[a,b,c] e^b∧e^c
            # collect pairs b<c with coefficient C[a,b,c]
            for b,c in combinations(range(n),2):
                coeff=C.get((a,b,c),0.0)
                if abs(coeff)<1e-14: continue
                seq=list(form[:pos])+[b,c]+list(form[pos+1:])
                # if duplicates ->0
                if len(set(seq))<k+1: continue
                # sign from moving d e position: (-1)^{pos} times wedge reorder sign
                sgn=(-1)**pos * wedge_sign(seq)
                D[idx_next[tuple(sorted(seq))],j]+=sgn*coeff
    return D,basis,basis_next

def nullspace(A,tol=1e-9):
    # returns matrix whose columns span nullspace
    U,s,Vh=np.linalg.svd(A,full_matrices=True)
    rank=np.sum(s>tol*(np.max(s) if len(s) else 1))
    # for m x n, Vh rows n; nullspace rows rank:
    return Vh[rank:].conj().T, rank
