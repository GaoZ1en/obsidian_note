import sys; sys.path.append('work')
import numpy as np,itertools,time
from kse import K_matrices_from_factors
from fluxspace import get_basis34, round_Cfull
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v

def factors_round():
 l=1.;rp=rm=2**.5
 return [dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=[l/2,l/2,l/2]),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=[rp/2]*3),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=[rm/2]*3)]
def D_stack(K,Cfull):
 Ds=[]
 for a in range(11):
  for b in range(a+1,11):
   lhs=K[a]@K[b]-K[b]@K[a]
   rhs=-sum(Cfull.get((a,b,c),0)*K[c] for c in range(11))
   Ds.append(lhs-rhs)
 return np.vstack(Ds)
# background
factors=factors_round()
F0={(0,1,2,9):2.0,(3,4,5,9):2/2**.5,(6,7,8,9):2/2**.5}
K0,C0,eta=K_matrices_from_factors(factors,F0,'5antisym')
D0=D_stack(K0,C0)
U,s,Vh=np.linalg.svd(D0,full_matrices=True)
rank=np.sum(s>1e-7); W=Vh[rank:].conj().T  # 32 x8
Ucol=U[:,:rank] # 2112 x24
print("rank",rank,"W",W.shape)
def proj_res(Y):
 # Y shape 2112 x8; return projection orthogonal to Ucol vectorized (complex -> real constraints)
 P=Y-Ucol@(Ucol.conj().T@Y)
 return P
# perturbation params
forms35,_,_,_=get_basis34(C0)
Ns=len(forms35)
# build Fdict variations
def Fdict_from_c(c):
 fd=dict(F0)
 for j,val in enumerate(c):
  if val==0: continue
  for key,v in forms35[j].items():
   k=tuple(sorted(key)); fd[k]=fd.get(k,0.0)+val*v
 return fd
params=[]
# flux params
for j in range(Ns): params.append(('flux',j))
# metric params: scales/anisotropies
# define functions apply metric param
for name in ['x_plus','x_minus','y_space','y_time']:
 params.append(('metric',name))
h=1e-4
Ylist=[]; names=[]
t0=time.time()
for typ,val in params:
 if typ=='flux':
  c=np.zeros(Ns); c[val]=h
  Fd=Fdict_from_c(c)
  K1,C1,_=K_matrices_from_factors(factors,Fd,'5antisym')
  D1=D_stack(K1,C1)
 else:
  fac=[dict(f) for f in factors]
  # copy A lists
  for f in fac: f['A']=list(f['A'])
  if val=='x_plus':
   fac[1]['A']=[2**.5/2,2**.5/2,(1+h)*2**.5/2]
  elif val=='x_minus':
   fac[2]['A']=[2**.5/2,2**.5/2,(1+h)*2**.5/2]
  elif val=='y_space':
   fac[0]['A']=[0.5,0.5,(1+h)*0.5]
  elif val=='y_time':
   fac[0]['A']=[(1+h)*0.5,0.5,0.5]
  K1,C1,_=K_matrices_from_factors(fac,F0,'5antisym')
  D1=D_stack(K1,C1)
 dD=(D1-D0)/h
 Y=dD@W  # 2112 x8
 R=proj_res(Y)
 # constraints as complex vector flatten; remove numerical tiny
 vec=R.flatten(order='F')
 # real and imag constraints separately
 vec_real=np.concatenate([vec.real,vec.imag])
 # only keep rows with norm >1e-9? But actual constraints may be tiny due to precision; keep all huge 33k rows too big.
 # Instead compute Gram/constraint SVD in parameter space directly: accumulate M=Y_p^T Y_q; 
 Ylist.append(R); names.append((typ,val))
 print("param",typ,val,"proj norm",np.linalg.norm(R), "time",round(time.time()-t0,2))
# Build constraint matrix rows from projections: find nullspace of A where A columns correspond params.
# We have list of R_p shape (2112,8). For a parameter vector c, sum c_p R_p must be zero. Treat each (i,j) index as a row across params.
m=len(params)
# Stack R_p into big array shape (m, 2112*8) complex
Big=np.array([R.flatten() for R in Ylist])  # m x 16896 complex
# find c such that c @ Big =0 (c real). Split complex.
Mat=np.vstack([Big.real.T,Big.imag.T])  # 33792 x m
U2,s2,Vh2=np.linalg.svd(Mat,full_matrices=True)
tol=np.max(s2)*1e-8
rank2=np.sum(s2>tol)
print("constraint rank",rank2,"of",m,"null dim",m-rank2,"small sv",s2[-10:])
ns=Vh2[rank2:].T
for j in range(ns.shape[1]):
 col=ns[:,j]
 print("null direction",j, [(names[i],round(col[i],3)) for i in range(m) if abs(col[i])>1e-4])
np.savez('work/linear_deform.npz', ns=ns, names=np.array([str(n) for n in names],dtype=object), s2=s2)
