import numpy as np
from itertools import combinations, permutations
from forms import build_d_operator, nullspace, wedge_sign

def round_Cfull(l=1.0,rp=2**0.5,rm=2**0.5):
    Csu={}
    for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
        Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
    Csl={}
    for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
        Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
    Cfull={}
    for off,C,A in [(0,Csl,[l/2]*3),(3,Csu,[rp/2]*3),(6,Csu,[rm/2]*3)]:
        for (a,b,c),v in C.items(): Cfull[(off+a,off+b,off+c)]=A[a]/(A[b]*A[c])*v
    return Cfull

def weight(tup):
    w1=sum(1 if i==3 else -1 if i==4 else 0 for i in tup)
    w2=sum(1 if i==6 else -1 if i==7 else 0 for i in tup)
    return (w1,w2)

def get_basis34(Cfull=None):
    if Cfull is None: Cfull=round_Cfull()
    D,basis,bn=build_d_operator(Cfull,11,4)
    keep=[j for j,f in enumerate(basis) if weight(f)==(0,0)]
    Dred=D[:,keep]
    w5=[i for i,f in enumerate(bn) if weight(f)==(0,0)]
    D5=Dred[w5,:]
    ns,rank=nullspace(D5)
    # ns shape (len(keep), ncoef); each column is closed U1 invariant 4-form in keep monomials
    # convert each column to full 4-form dict
    forms_list=[]
    for col in range(ns.shape[1]):
        fd={}
        for i,j in enumerate(keep):
            val=ns[i,col]
            if abs(val)>1e-10:
                fd[basis[j]]=val
        forms_list.append(fd)
    return forms_list,ns,basis,keep

def to_ordered_matrix(forms_list):
    # list of dict 4-form; build all ordered component keys present
    comps={}
    rows=[]
    for fi,fd in enumerate(forms_list):
        temp={}
        for key,val in fd.items():
            base=list(key)
            for perm in permutations(range(4)):
                inv=0
                for i in range(4):
                    for j in range(i+1,4):
                        if perm[i]>perm[j]: inv+=1
                sgn=(-1)**inv
                tup=tuple(base[p] for p in perm)
                temp[tup]=temp.get(tup,0)+sgn*val
        for tup,v in temp.items(): comps.setdefault(tup,{})[fi]=v
    keys=list(comps.keys())
    V=np.zeros((len(keys),len(forms_list)))
    for r,tup in enumerate(keys):
        for fi,v in comps[tup].items(): V[r,fi]=v
    return keys,V
