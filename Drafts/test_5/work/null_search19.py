import sys,time
sys.path.append('work')
import numpy as np
from itertools import combinations,permutations
from forms import build_d_operator,wedge_sign
from null_branch import *
from check_solution import M_tensor,F_norm
from maxwell import d_matrix,star_matrix,wedge_square_matrix
from general_geom import solve_spin_conn_general
from scipy.optimize import least_squares
# build invariant closed basis19 old coframe
Gtest,Cold=build_old(0.25,0.0,2**.5/2,2**.5/2,1,1)
Dop,basis4,bn=build_d_operator(Cold,11,4)
idx4={t:i for i,t in enumerate(basis4)}
Lmat=np.zeros((len(basis4),len(basis4)))
map1={0:[(2,1.0)],2:[(1,1.0)]}
for j,f in enumerate(basis4):
 for pos,a in enumerate(f):
  for b,coef in map1.get(a,[]):
   seq=list(f[:pos])+[b]+list(f[pos+1:])
   if len(set(seq))<4: continue
   Lmat[idx4[tuple(sorted(seq))],j]+=(-1)**pos*wedge_sign(seq)*coef
def wt(t):
 w1=sum(1 if i==3 else -1 if i==4 else 0 for i in t);w2=sum(1 if i==6 else -1 if i==7 else 0 for i in t);return w1,w2
keep=[j for j,f in enumerate(basis4) if wt(f)==(0,0)]
Lk=Lmat[np.ix_(keep,keep)]
w5=[i for i,f in enumerate(bn) if wt(f)==(0,0)]
Dk=Dop[:,keep][w5,:]
A=np.vstack([Lk,Dk]);U,s,Vh=np.linalg.svd(A,full_matrices=True);r=np.sum(s>1e-8);ns=Vh[r:].conj().T
N=ns.shape[1];print("N",N)
basis_forms=[]
for j in range(N):
 fd={}
 for ii,jj in enumerate(keep):
  if abs(ns[ii,j])>1e-9: fd[basis4[jj]]=ns[ii,j]
 basis_forms.append(fd)
# full 330 basis old for transform convenience: use combinations
B4=list(combinations(range(11),4)); sid4={t:i for i,t in enumerate(B4)}
Vs_old=np.zeros((len(B4),N))
for j,fd in enumerate(basis_forms):
 for key,val in fd.items(): Vs_old[sid4[key],j]=val
eta=np.diag([-1.]+[1.]*10)
def transform_matrix_4(P):
 # map old sorted coeff vector to orth sorted: T[I,J]=det(P[J,I])
 M=np.zeros((len(B4),len(B4)))
 for i,I in enumerate(B4):
  for j,J in enumerate(B4):
   M[i,j]=np.linalg.det(P[np.ix_(list(J),list(I))])
 return M
def residual(vars,mu,fix_x=False):
 # vars: ap,am,x, c(N) with f fixed .25 and xp=xm=x
 ap,am,x=vars[:3]; c=vars[3:]
 f=0.25; xp=x; xm=x
 if ap<=0 or am<=0 or x<=0: return np.ones(11)*100
 P,Corth,Ric,signs,G=setup_null(f,mu,ap,am,xp,xm)
 Fold=Vs_old@c
 Forth_vec=transform_vec_blocks(Fold,P)
 Forth={B4[i]:Forth_vec[i] for i in range(len(B4)) if abs(Forth_vec[i])>1e-12}
 M=M_tensor(Forth,eta);F2=F_norm(Forth,eta)
 RHS=(1/12)*(M-(1/12)*eta*F2)
 out=[Ric[i,i]-RHS[i,i] for i in range(11)]
 return np.array(out)
if __name__=='__main__':
 Fold_init={(0,1,2,9):0.2498,(3,4,5,9):0.4996,(6,7,8,9):0.4996,(1,2,5,8):0.079,(1,3,4,8):0.079,(1,5,6,7):-0.079}
 v_init=np.zeros(len(B4))
 for key,val in Fold_init.items(): v_init[sid4[key]]=val
 cinit=np.linalg.lstsq(Vs_old,v_init,rcond=None)[0]
 x0=np.r_[np.array([0.7068,0.7068,1.0]),cinit]
 print("proj resid",np.linalg.norm(Vs_old@cinit-v_init),"res known",np.linalg.norm(residual(x0,-0.1)))
 for xtry in [1.1,0.9]:
  xp=x0.copy();xp[2]=xtry
  sol=least_squares(lambda v:residual(v,-0.1),xp,method='trf',max_nfev=60,ftol=1e-10,xtol=1e-10)
  rn=np.linalg.norm(residual(sol.x,-0.1))
  print("xtry",xtry,"rn",rn,"ap,am,x",np.round(sol.x[:3],4),"c norm",np.linalg.norm(sol.x[3:]))
  if rn<1e-4: np.save('work/null19_sol.npy',sol.x)
