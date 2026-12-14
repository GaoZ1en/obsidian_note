import sys,time
sys.path.append('work')
import numpy as np
from itertools import combinations,permutations
from forms import build_d_operator,nullspace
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
def wt(tup):
 w1=sum(1 if i==3 else -1 if i==4 else 0 for i in tup)
 w2=sum(1 if i==6 else -1 if i==7 else 0 for i in tup)
 return w1,w2
l=1.;rp=rm=2**.5
factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=[l/2]*3),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=[rp/2]*3),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=[rm/2]*3)]
Ric,Cfull,eta=kinetic_matrices_and_ricci(factors)
D,basis,bn=build_d_operator(Cfull,11,4)
cond=lambda t: (wt(t)[0]+wt(t)[1])==0
keep=[j for j,f in enumerate(basis) if cond(f)]
w5=[i for i,f in enumerate(bn) if cond(f)]
ns,rank=nullspace(D[:,keep][w5,:])
N=ns.shape[1]; print("N",N)
# sorted vector basis
B4=list(combinations(range(11),4)); sid={t:i for i,t in enumerate(B4)}
Vs=np.zeros((len(B4),N))
for jj,j in enumerate(keep): Vs[sid[basis[j]],:]=ns[jj,:]
# ordered rows
rows={}
for si,tup in enumerate(B4):
 v=Vs[si]
 if np.linalg.norm(v)<1e-14: continue
 for perm in permutations(range(4)):
  inv=sum(1 for i in range(4) for j in range(i+1,4) if perm[i]>perm[j])
  key=tuple(tup[p] for p in perm); rows[key]=(-1)**inv*v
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
nz_lin=[i for i in range(Lin.shape[0]) if np.linalg.norm(Lin[i])>1e-11]
nz_ff=[r for r in Qff if np.linalg.norm(Qff[r])>1e-11]
max_rows=sorted(set(nz_lin)|set(nz_ff));Qff_arr=np.array([Qff.get(r,np.zeros((N,N))) for r in max_rows]);Lin_sel=Lin[max_rows]
offdiag=[(i,j) for i in range(11) for j in range(i+1,11)]
def res(c):
 M=np.zeros((11,11))
 for M_ in range(11):
  for Nn in range(11): M[M_,Nn]=c@Qs[(M_,Nn)]@c
 F2=c@QF2@c;RHS=(1/12)*(M-(1/12)*eta*F2)
 out=[Ric[i]-RHS[i,i] for i in range(11)]+[-RHS[i,j] for i,j in offdiag]
 out+=list(Lin_sel@c+0.5*np.einsum('kij,i,j->k',Qff_arr,c,c))
 return np.array(out)
def Fdict(c):
 fd={}
 for jj in range(N):
  val=c[jj]
  if abs(val)<1e-12: continue
  for jj2,j in enumerate(keep): fd[basis[j]]=fd.get(basis[j],0)+val*ns[jj2,jj]
 return fd
if __name__=='__main__':
 sols=[]
 np.random.seed(5); t0=time.time()
 for tr in range(40):
  c0=np.random.randn(N)*2
  sol=least_squares(res,c0,method='lm',max_nfev=1000,ftol=1e-11,xtol=1e-11)
  rn=np.linalg.norm(res(sol.x))
  if rn<1e-6*np.sqrt(len(sol.fun)):
   x=sol.x/np.linalg.norm(sol.x); dup=False
   for y,fd,nul in sols:
    if abs(abs(x@(y/np.linalg.norm(y)))-1)<1e-4: dup=True
   if not dup:
    fd=Fdict(sol.x)
    K,Cf,etaK=K_matrices_from_factors(factors,fd,'5antisym')
    nul,Dd=defects_and_solution_dim(K,Cf)
    sols.append((sol.x,fd,nul))
    print("tr",tr,"rn",rn,"norm",np.linalg.norm(sol.x),"null",nul,"ncomp",len(fd))
 print("total",len(sols),"time",round(time.time()-t0,2))
 import pickle
 pickle.dump(sols,open('work/sols_diagU1.pkl','wb'))
