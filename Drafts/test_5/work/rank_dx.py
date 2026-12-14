import sys,time
sys.path.append('work')
import numpy as np
from itertools import combinations
from forms import wedge_sign
from fluxspace import round_Cfull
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
# closed 3-forms on 9d
B3=list(combinations(range(9),3));B4=list(combinations(range(9),4));idx4={t:i for i,t in enumerate(B4)}
D=np.zeros((len(B4),len(B3)))
for j,f in enumerate(B3):
 for pos,a in enumerate(f):
  for b,c in combinations(range(9),2):
   coef=Cfull.get((c,a,b),0)
   if abs(coef)<1e-14: continue
   seq=list(f[:pos])+[b,c]+list(f[pos+1:])
   if len(set(seq))<4: continue
   D[idx4[tuple(sorted(seq))],j]+=(-1)**pos*wedge_sign(seq)*coef
U,s,Vh=np.linalg.svd(D,full_matrices=True); rank=np.sum(s>1e-9); basis3=Vh[rank:].T  # 84 x30
N=basis3.shape[1]; print("N",N)
# monomial 3-form -> F=Omega∧dx index9 ; sorted key
monoQ3=[]
for t in B3:
 key=tuple(sorted(list(t)+[9]))
 monoQ3.append(F_to_Q({key:1.0},'5antisym',-8.0))
Qcols=[]
for j in range(N):
 Qs=[np.zeros((32,32),dtype=complex) for _ in range(11)]
 for i,val in enumerate(basis3[:,j]):
  if abs(val)>1e-12:
   for a in range(11): Qs[a]+=val*monoQ3[i][a]
 Qcols.append(Qs)
Kspin,_,_=K_matrices_from_factors(factors,{},'5antisym')
pairs=[(a,b) for a in range(11) for b in range(a+1,11)]
def build(c):
 Qs=[np.zeros((32,32),dtype=complex) for _ in range(11)]
 for j,val in enumerate(c):
  if abs(val)>1e-14:
   for a in range(11): Qs[a]+=val*Qcols[j][a]
 K=[Kspin[a]+Qs[a] for a in range(11)]
 Ds=[]
 for a,b in pairs:
  lhs=K[a]@K[b]-K[b]@K[a];rhs=-sum(Cfull.get((c,a,b),0)*K[c] for c in range(11));Ds.append(lhs-rhs)
 return np.vstack(Ds),K
# block projectors
vals,vec=np.linalg.eigh(__import__('kse').Gup[9]); Bp=vec[:,np.where(vals>0)[0]]; Bm=vec[:,np.where(vals<0)[0]]
def obj(c,mode):
 Dm,_=build(c)
 if mode=='full16':
  s=np.linalg.svd(Dm,compute_uv=False); return np.sum(s[-16:]**2)
 if mode=='plus':
  s=np.linalg.svd(Dm@Bp,compute_uv=False); return np.sum(s**2)
 if mode=='minus':
  s=np.linalg.svd(Dm@Bm,compute_uv=False); return np.sum(s**2)
def grad(c,mode,h=1e-5):
 g=np.zeros(N); f=obj(c,mode)
 for j in range(N):
  cp=c.copy();cp[j]+=h;cm=c.copy();cm[j]-=h;g[j]=(obj(cp,mode)-obj(cm,mode))/(2*h)
 return f,g
if __name__=='__main__':
 # simple c
 v=np.zeros(84)
 for key,val in {(0,1,2):2/l,(3,4,5):2/rp,(6,7,8):2/rm}.items():
  v[B3.index(tuple(sorted(key)))]=val
 # project onto closed basis: since v closed, c= (basis3^T basis3)^{-1} basis3^T v; basis cols orthonormal from Vh
 csimple=basis3.T@v
 print("simple resid",np.linalg.norm(basis3@csimple-v))
 for mode in ['plus','minus','full16']:
  print("mode",mode,"simple obj",obj(csimple,mode))
  np.random.seed(1);best=1e9
  starts=[csimple+np.random.randn(N)*0.2 for _ in range(3)]+[np.random.randn(N)*1.5 for _ in range(3)]
  for c0 in starts:
   res=minimize(lambda c: grad(c,mode),c0,jac=True,method='L-BFGS-B',options={'maxiter':300,'ftol':1e-15,'gtol':1e-12})
   if res.fun<best: best=res.fun;bestc=res.x
   print("  ->",res.fun)
  print("mode",mode,"best",best,"normc",np.linalg.norm(bestc))
  # svals at best
  Dm,_=build(bestc); s=np.linalg.svd(Dm,compute_uv=False)
  if mode=='plus': s=np.linalg.svd(Dm@Bp,compute_uv=False)
  if mode=='minus': s=np.linalg.svd(Dm@Bm,compute_uv=False)
  print("  svals bottom",np.round(s[-16:],4))
  np.save(f'work/rank_dx_{mode}.npy',bestc)
