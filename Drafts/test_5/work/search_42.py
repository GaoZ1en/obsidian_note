import sys,time,pickle
sys.path.append('work')
import numpy as np
from itertools import combinations,permutations
from check_solution import kinetic_matrices_and_ricci
from maxwell import d_matrix,star_matrix,wedge_square_matrix
from kse import K_matrices_from_factors,defects_and_solution_dim
from scipy.optimize import least_squares
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
l=1.;rp=rm=2**.5
factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=[l/2]*3),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=[rp/2]*3),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=[rm/2]*3)]
Ric,Cfull,eta=kinetic_matrices_and_ricci(factors)
def omega(off,axis):
 idx=[off+i for i in range(3)];return [x for i,x in enumerate(idx) if i!=axis]
forms=[]
for off in [0,3,6]:
 for t in [9,10]: forms.append(tuple(sorted([off,off+1,off+2,t])))
for A,B in [(0,3),(0,6),(3,6)]:
 for ia in range(3):
  for ib in range(3): forms.append(tuple(sorted(omega(A,ia)+omega(B,ib))))
for off in [0,3,6]:
 for ia in range(3): forms.append(tuple(sorted(omega(off,ia)+[9,10])))
# unique
forms=list(dict.fromkeys(forms));N=len(forms);print("N",N)
B4=list(combinations(range(11),4));sid={t:i for i,t in enumerate(B4)};Vs=np.zeros((len(B4),N))
for j,f in enumerate(forms): Vs[sid[f],j]=1.0
rows={}
for si,tup in enumerate(B4):
 v=Vs[si]
 if np.linalg.norm(v)<1e-14: continue
 for perm in permutations(range(4)):
  inv=sum(1 for i in range(4) for j in range(i+1,4) if perm[i]>perm[j]);key=tuple(tup[p] for p in perm);rows[key]=(-1)**inv*v
Qs={}
for M in range(11):
 for Nn in range(11):
  Q=np.zeros((N,N))
  for key,v in rows.items():
   m,p,q,r=key
   if m!=M: continue
   k2=(Nn,p,q,r)
   if k2 in rows: Q+=eta[p,p]*eta[q,q]*eta[r,r]*np.outer(v,rows[k2])
  Qs[(M,Nn)]=Q
QF2=np.zeros((N,N))
for key,v in rows.items():
 m,p,q,r=key;QF2+=eta[m,m]*eta[p,p]*eta[q,q]*eta[r,r]*np.outer(v,v)
D78=d_matrix(Cfull,7);S7=star_matrix(4,11);Lin=D78@S7@Vs
pairs,n8=wedge_square_matrix();Qff={}
for r,i1,i2,sgn in pairs:
 if r not in Qff: Qff[r]=np.zeros((N,N))
 Qff[r]+=sgn*np.outer(Vs[i1],Vs[i2])
nz_lin=[i for i in range(Lin.shape[0]) if np.linalg.norm(Lin[i])>1e-11];nz_ff=[r for r in Qff if np.linalg.norm(Qff[r])>1e-11]
max_rows=sorted(set(nz_lin)|set(nz_ff));Qff_arr=np.array([Qff.get(r,np.zeros((N,N))) for r in max_rows]);Lin_sel=Lin[max_rows]
offdiag=[(i,j) for i in range(11) for j in range(i+1,11)]
def res(c):
 M=np.zeros((11,11))
 for M_ in range(11):
  for Nn in range(11):M[M_,Nn]=c@Qs[(M_,Nn)]@c
 F2=c@QF2@c;RHS=(1/12)*(M-(1/12)*eta*F2)
 out=[Ric[i]-RHS[i,i] for i in range(11)]+[-RHS[i,j] for i,j in offdiag]
 out+=list(Lin_sel@c+0.5*np.einsum('kij,i,j->k',Qff_arr,c,c));return np.array(out)
def Fdict(c):
 fd={}
 for j,val in enumerate(c):
  if abs(val)>1e-10: fd[forms[j]]=fd.get(forms[j],0)+val
 return fd
if __name__=='__main__':
 sols=[];np.random.seed(3);t0=time.time()
 for tr in range(80):
  c0=np.random.randn(N)*2
  sol=least_squares(res,c0,method='lm',max_nfev=1200,ftol=1e-12,xtol=1e-12)
  rn=np.linalg.norm(res(sol.x))
  if rn<1e-6:
   x=sol.x/np.linalg.norm(sol.x);dup=False
   for y,fd,nul in sols:
    if abs(abs(x@(y/np.linalg.norm(y)))-1)<1e-4: dup=True
   if not dup:
    fd=Fdict(sol.x);K,Cf,etaK=K_matrices_from_factors(factors,fd,'5antisym');nul,Dd=defects_and_solution_dim(K,Cf)
    sols.append((sol.x,fd,nul));print("tr",tr,"norm",round(np.linalg.norm(sol.x),2),"null",nul,"time",round(time.time()-t0,1),flush=True)
 print("total",len(sols));pickle.dump(sols,open('work/sols_42.pkl','wb'))
