import sys,time
sys.path.append('work')
import numpy as np
from itertools import combinations
from forms import build_d_operator,nullspace
from fluxspace import round_Cfull
from gammas import solve_spin_conn
from kse import F_to_Q, K_matrices_from_factors
from scipy.optimize import minimize
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
l=1.;rp=rm=2**.5
factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=[l/2]*3),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=[rp/2]*3),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=[rm/2]*3)]
Cfull=round_Cfull(l,rp,rm)
D,basis,bn=build_d_operator(Cfull,11,4)
ns,rankd=nullspace(D); N=ns.shape[1]; print("closed dim",N)
# ordered all 4-tuples list
monos=list(combinations(range(11),4)); mid={t:i for i,t in enumerate(monos)}
# Q per monomial 4form
monoQ=[F_to_Q({m:1.0},'5antisym',-8.0) for m in monos]
# Q for basis coefficient: Qcol[j] list 11 matrices
Qcols=[]
for j in range(N):
    col=ns[:,j]
    Qs=[np.zeros((32,32),dtype=complex) for _ in range(11)]
    for i,val in enumerate(col):
        if abs(val)>1e-12:
            for a in range(11): Qs[a]+=val*monoQ[i][a]
    Qcols.append(Qs)
# base Kspin and C
Fzero={}
# get Kspin via K_matrices with zero F
Kspin,Cfull2,_=K_matrices_from_factors(factors,{},'5antisym')
K0=Cfull2
# D stack function from K and Q
pairs=[(a,b) for a in range(11) for b in range(a+1,11)]
def Dmap_from_Q(Qs):
 K=[Kspin[a]+Qs[a] for a in range(11)]
 Ds=[]
 for a,b in pairs:
  lhs=K[a]@K[b]-K[b]@K[a]
  rhs=-sum(Cfull.get((c,a,b),0)*K[c] for c in range(11))
  Ds.append(lhs-rhs)
 return np.vstack(Ds)
def Dmap(c):
 Qs=[np.zeros((32,32),dtype=complex) for _ in range(11)]
 for j,val in enumerate(c):
  if abs(val)>1e-14:
   for a in range(11): Qs[a]+=val*Qcols[j][a]
 return Dmap_from_Q(Qs)
# precompute dD per parameter at current K? derivative depends on K (linear in c) so dD(c)=dD0 + sum c dD2.
# We can compute derivative of Dmap at any c using dK=Qcols[j].
def Dmap_and_derivs(c):
 Qs=[np.zeros((32,32),dtype=complex) for _ in range(11)]
 for j,val in enumerate(c):
  if abs(val)>1e-14:
   for a in range(11): Qs[a]+=val*Qcols[j][a]
 K=[Kspin[a]+Qs[a] for a in range(11)]
 Ds=[]; dDs=[]
 for a,b in pairs:
  lhs=K[a]@K[b]-K[b]@K[a]
  rhs=-sum(Cfull.get((c,a,b),0)*K[c] for c in range(11))
  Ds.append(lhs-rhs)
 # derivatives for each j
 for j in range(N):
  dQ=Qcols[j]; ders=[]
  for a,b in pairs:
   lhs=dQ[a]@K[b]+K[a]@dQ[b]-dQ[b]@K[a]-K[b]@dQ[a]
   rhs=-sum(Cfull.get((c,a,b),0)*dQ[c] for c in range(11))
   ders.append(lhs-rhs)
  dDs.append(np.vstack(ders))
 return np.vstack(Ds),dDs
def objgrad(c,ngrad=16):
 if np.linalg.norm(c)<1e-14: c=c+1e-12
 Dm,dDs=Dmap_and_derivs(c)
 U,s,Vh=np.linalg.svd(Dm,full_matrices=False)
 # sum of smallest ngrad singular values (linear) plus maybe squares
 # indices sorted descending in s; smallest are last ngrad
 idx=np.arange(len(s)-ngrad,len(s))
 val=np.sum(s[idx]**2)
 g=np.zeros(N)
 Uc=U[:,idx]; Vc=Vh[idx,:].conj().T # V columns
 # for each j compute u^H dD v for each k
 for j in range(N):
  # eta=Uc^H dDs[j] Vc (ngrad x ngrad?) Actually Vc has columns v_k, want diagonal u_k^H dD v_k
  temp=dDs[j]@Vc  # 2112 x ngrad
  eta=np.einsum('ik,ik->k',Uc.conj(),temp).real
  g[j]=np.sum(2*s[idx]*eta)
 return val,g
if __name__=='__main__':
 # test at simple F: express simple flux in basis ns: solve Vsorted * c = v
 B4=monos; sid={t:i for i,t in enumerate(B4)}
 v=np.zeros(330); v[sid[(0,1,2,9)]]=2.0; v[sid[(3,4,5,9)]]=2/2**.5; v[sid[(6,7,8,9)]]=2/2**.5
 csimple=np.linalg.lstsq(ns.T,v*0+ (ns.T@v),rcond=None)[0] if False else None
 # ns is coefficients of closed basis in monomial space: v_closed = ns @ c. Solve ns c = v via lstsq
 csimple=np.linalg.lstsq(ns,v,rcond=None)[0]
 print("simple residual",np.linalg.norm(ns@csimple-v))
 print("obj at simple",objgrad(csimple)[0])
 np.random.seed(8)
 best=1e9;bestc=None
 for tr in range(3):
  c0=np.random.randn(N)*1.0
  print("start",tr,"obj",objgrad(c0)[0])
  res=minimize(lambda c: objgrad(c),c0,jac=True,method='L-BFGS-B',options={'maxiter':200,'ftol':1e-14,'gtol':1e-10})
  print("tr",tr,"success",res.success,res.fun,res.message)
  if res.fun<best: best=res.fun; bestc=res.x
  # also start from perturbed simple
  c1=csimple+np.random.randn(N)*0.2
  res=minimize(lambda c: objgrad(c),c1,jac=True,method='L-BFGS-B',options={'maxiter':200,'ftol':1e-14,'gtol':1e-10})
  print(" simple pert",res.fun)
  if res.fun<best: best=res.fun;bestc=res.x
 np.save('work/rank_min_best.npy',bestc)
 print("best",best)
