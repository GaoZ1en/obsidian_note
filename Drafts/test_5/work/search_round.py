import sys, time, pickle
sys.path.append('work')
import numpy as np
from itertools import combinations, permutations
from fluxspace import get_basis34, round_Cfull, to_ordered_matrix
from check_solution import kinetic_matrices_and_ricci, M_tensor, F_norm
from maxwell import sorted_vec_from_dict, d_matrix, star_matrix, wedge_square_matrix
from scipy.optimize import least_squares

# factors
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
l=1.;rp=2**.5;rm=2**.5
factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=[l/2]*3),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=[rp/2]*3),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=[rm/2]*3)]
Ric,Cfull,eta=kinetic_matrices_and_ricci(factors)
forms35,ns,basis,keep=get_basis34(Cfull)
N=len(forms35); print("N",N)
keys_order,Vord=to_ordered_matrix(forms35)  # rows ordered 4-tuples
row_index={k:i for i,k in enumerate(keys_order)}
# sort components matrix
sorted_basis=list(combinations(range(11),4))
sid={t:i for i,t in enumerate(sorted_basis)}
Vsorted=np.zeros((len(sorted_basis),N))
for j,fd in enumerate(forms35):
    for key,val in fd.items(): Vsorted[sid[tuple(sorted(key))],j]+=val
# Precompute Einstein quadratic M and F2
Qs={}
for M in range(11):
    for Nn in range(11):
        Q=np.zeros((N,N))
        for row,(m,p,q,r) in enumerate(keys_order):
            if m!=M: continue
            key2=(Nn,p,q,r)
            if key2 in row_index:
                r2=row_index[key2]
                sign=eta[p,p]*eta[q,q]*eta[r,r]
                Q += sign*np.outer(Vord[row],Vord[r2])
        Qs[(M,Nn)]=Q
# F2 quadratic matrix
QF2=np.zeros((N,N))
for row,(m,p,q,r) in enumerate(keys_order):
    sign=eta[m,m]*eta[p,p]*eta[q,q]*eta[r,r]
    QF2 += sign*np.outer(Vord[row],Vord[row])
def M_eval(c):
    M=np.zeros((11,11))
    for M_ in range(11):
        for Nn in range(11):
            M[M_,Nn]=c@Qs[(M_,Nn)]@c
    return M
def F2_eval(c): return c@QF2@c
# Maxwell linear d*F and quadratic F∧F
D78=d_matrix(Cfull,7); S7=star_matrix(4,11)
# d*F = D78 @ S7 @ Vsorted @ c
Lin=(D78@S7@Vsorted)  # shape (len7? D78 is 8form x 7form; S7 7formx4form) 
# remove rows zero? keep all
pairs,n8=wedge_square_matrix()
# precompute Qff[r] only for nonzero rows; build dictionary row-> NxN
Qff={}
for r,i1,i2,sgn in pairs:
    if r not in Qff: Qff[r]=np.zeros((N,N))
    Qff[r]+= sgn*np.outer(Vsorted[i1],Vsorted[i2])
# Note double count? pair list includes all ordered i1,i2; fine.
nz_rows=[r for r in Qff if np.linalg.norm(Qff[r])>1e-12]
print("n8",n8,"nonzero ff rows",len(nz_rows),"Lin nonzero rows",np.sum(np.linalg.norm(Lin,axis=1)>1e-12))
Lin_rows=[i for i in range(Lin.shape[0]) if np.linalg.norm(Lin[i])>1e-12]
max_rows=sorted(set(Lin_rows)|set(nz_rows))
Qff_arr=np.array([Qff.get(r,np.zeros((N,N))) for r in max_rows])
Lin_nz=Lin[max_rows]

# residual
offdiag_indices=[(i,j) for i in range(11) for j in range(i+1,11)]
def residual(c, with_maxwell=True):
    c=np.asarray(c)
    M=M_eval(c); F2=F2_eval(c)
    RHS=(1/12)*(M - (1/12)*eta*F2)
    res=[Ric[i]-RHS[i,i] for i in range(11)]
    res += [ -RHS[i,j] for (i,j) in offdiag_indices]
    if with_maxwell:
        res += list(Lin_nz@c + 0.5*np.einsum('kij,i,j->k',Qff_arr,c,c))
    return np.array(res)

# test simple background represented in basis c by projecting? We don't have coeffs; least_squares should find.
def Fdict_from_c(c):
    fd={}
    for j,val in enumerate(c):
        if abs(val)<1e-12: continue
        for key,v in forms35[j].items():
            k=tuple(sorted(key)); fd[k]=fd.get(k,0.0)+val*v
    return fd

if __name__=='__main__':
    print("initial residual random norm",np.linalg.norm(residual(np.random.randn(N))))
    solutions=[]
    np.random.seed(3)
    for trial in range(60):
        c0=np.random.randn(N)*2.0
        try:
            sol=least_squares(lambda c: residual(c,True), c0, method='lm', max_nfev=3000, ftol=1e-11, xtol=1e-11, gtol=1e-11)
        except Exception as e:
            print("err",e); continue
        rn=np.linalg.norm(residual(sol.x,True))
        if rn<1e-6*np.sqrt(len(sol.fun))/1.0 and np.linalg.norm(sol.x)>1e-3:
            # dedup
            x=sol.x/np.linalg.norm(sol.x)
            dup=False
            for y,fd in solutions:
                if abs(abs(x@(y/np.linalg.norm(y)))-1)<1e-4: dup=True
            if not dup:
                solutions.append((sol.x,Fdict_from_c(sol.x)))
                print("trial",trial,"success rn",rn,"norm",np.linalg.norm(sol.x),"nsol",len(solutions))
    print("total distinct",len(solutions))
    with open('work/solutions_round.pkl','wb') as f: pickle.dump(solutions,f)
