import numpy as np
from itertools import combinations, permutations
from forms import wedge_sign

def sorted_vec_from_dict(Fdict):
    # Fdict sorted tuple -> value
    basis=list(combinations(range(11),4))
    idx={t:i for i,t in enumerate(basis)}
    v=np.zeros(len(basis))
    for key,val in Fdict.items():
        t=tuple(sorted(key))
        v[idx[t]]+=val
    return v,basis

def d_matrix(C,k):
    # d maps k-forms to (k+1) forms in sorted basis, same as forms.build_d_operator
    n=11
    basis=list(combinations(range(n),k)); bn=list(combinations(range(n),k+1))
    idxn={t:i for i,t in enumerate(bn)}
    D=np.zeros((len(bn),len(basis)))
    for j,form in enumerate(basis):
        for pos,a in enumerate(form):
            for b,c in combinations(range(n),2):
                coeff=C.get((a,b,c),0.0)
                if abs(coeff)<1e-14: continue
                seq=list(form[:pos])+[b,c]+list(form[pos+1:])
                if len(set(seq))<k+1: continue
                sgn=(-1)**pos * wedge_sign(seq)
                D[idxn[tuple(sorted(seq))],j]+=sgn*coeff
    return D

def star_matrix(p=4,n=11):
    # maps p-form sorted coeff to (n-p)-form coeff
    eta_diag=[-1.0]+[1.0]*(n-1)
    Bp=list(combinations(range(n),p)); Bq=list(combinations(range(n),n-p))
    idxq={t:i for i,t in enumerate(Bq)}
    S=np.zeros((len(Bq),len(Bp)))
    allidx=list(range(n))
    for j,I in enumerate(Bp):
        J=tuple(i for i in allidx if i not in I)
        # sign permutation [I,J] to sorted
        seq=list(I)+list(J)
        # inversions
        inv=0
        for a in range(n):
            for b in range(a+1,n):
                if seq[a]>seq[b]: inv+=1
        s=(-1)**inv
        prod=1.0
        for i in I: prod*=eta_diag[i]
        S[idxq[J],j]=s*prod
    return S

def wedge_square_matrix(): # quadratic map 4-form to 8-form
    B4=list(combinations(range(11),4)); B8=list(combinations(range(11),8))
    idx8={t:i for i,t in enumerate(B8)}
    # F∧F component on sorted J: sum over ordered splitting into two 4-tuples; since F∧F = Σ_{I<K?}
    # We'll compute bilinear by ordered components; easier build for each pair of sorted I1,I2 with union J size8.
    pairs=[]
    for i1 in range(len(B4)):
        I1=B4[i1]
        for i2 in range(len(B4)):
            I2=B4[i2]
            U=set(I1)|set(I2)
            if len(U)!=8 or len(set(I1)&set(I2))!=0: continue
            J=tuple(sorted(U))
            # F∧F = sum_{I1,I2} F_I1 F_I2 e^{I1}∧e^{I2} (ordered all, no 1/2 when summing both)
            seq=list(I1)+list(I2)
            sgn=wedge_sign(seq)
            pairs.append((idx8[J],i1,i2,sgn))
    return pairs,len(B8)

def maxwell_residual(Fdict,Cfull,cs_coeff=0.5):
    v4,b4=sorted_vec_from_dict(Fdict)
    D47=d_matrix(Cfull,4)
    # dF check
    dF=D47@v4
    D78=d_matrix(Cfull,7)
    S7=star_matrix(4,11)
    v7=S7@v4
    dstar=D78@v7
    pairs,n8=wedge_square_matrix()
    ff=np.zeros(n8)
    for r,i1,i2,sgn in pairs:
        ff[r]+= sgn*v4[i1]*v4[i2]
    # Note this double counts each ordered; F∧F defined sum over all I1,I2 coefficients exactly this; no 1/2? Differential form wedge expansion: F=1/4!? Our v4 components F_I for sorted basis means F=Σ_{I sorted} F_I e^I. Then F∧F=Σ_{I,J} F_I F_J e^I∧e^J; pairs includes all ordered I,J, so exact. Good.
    return dF, dstar+cs_coeff*ff, dstar, ff
