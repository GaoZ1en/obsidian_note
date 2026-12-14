import sys; sys.path.append('work')
import numpy as np,time
from itertools import combinations
from kse import F_to_Q
from general_geom import build_base_C,orthonormalize,transform_C,solve_spin_conn_general,spin_K_from_Om,Gup
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
def weight(tup):
 w1=sum(1 if i==3 else -1 if i==4 else 0 for i in tup)
 w2=sum(1 if i==6 else -1 if i==7 else 0 for i in tup)
 return (w1,w2)
forms=[f for f in combinations(range(11),4) if weight(f)==(0,0)]
Cbase=build_base_C()
def make_K(G,Fdict):
 M,L,sg=orthonormalize(G)
 Cort=transform_C(Cbase,M,L)
 Om,Omup,Ric=solve_spin_conn_general(Cort,np.diag([-1.]+[1.]*10))
 K=spin_K_from_Om(Om)
 Q=F_to_Q(Fdict,'5antisym',-8.0)
 return [K[i]+Q[i] for i in range(11)],Cort,Ric
def D_stack(K,C):
 Ds=[]
 for a in range(11):
  for b in range(a+1,11):
   lhs=K[a]@K[b]-K[b]@K[a]; rhs=-sum(C.get((c,a,b),0)*K[c] for c in range(11)); Ds.append(lhs-rhs)
 return np.vstack(Ds)
l=1.;rp=rm=2**.5
A=np.array([l/2]*3+[rp/2]*3+[rm/2]*3+[1,1]); signs=np.array([-1.]+[1.]*10)
G0=np.diag(signs*A**2)
F0={(0,1,2,9):2.0,(3,4,5,9):2/2**.5,(6,7,8,9):2/2**.5}
K0,C0,Ric=make_K(G0,F0); D0=D_stack(K0,C0)
U,s,Vh=np.linalg.svd(D0,full_matrices=True); rank=np.sum(s>1e-7); W=Vh[rank:].conj().T; Ucol=U[:,:rank]
print("rank",rank,"W",W.shape)
def projR(dD): 
 Y=dD@W; return (Y-Ucol@(Ucol.conj().T@Y)).flatten()
h=1e-5; Rlist=[]; names=[]; t0=time.time()
# flux variations
for j,key in enumerate(forms):
 Fp=dict(F0);Fm=dict(F0);Fp[key]=Fp.get(key,0)+h;Fm[key]=Fm.get(key,0)-h
 Kp,_,_=make_K(G0,Fp);Km,_,_=make_K(G0,Fm)
 dD=(D_stack(Kp,C0)-D_stack(Km,C0))/(2*h)
 Rlist.append(projR(dD)); names.append(('f',key))
# metric diagonal params: x_plus,x_minus,y_space,y_time
def G_variant(kind,hh):
 G=G0.copy()
 if kind=='x_plus':
  A2=list(A); A2[3]*=1+hh; A2[4]*=1+hh; A2[5]*=1+hh # sphere radius scale? squashing needs axis only vs base! 
 # we'll define directly below
 return G
# Better modify metric components: sphere squashing scales axis component f5? Background A same; changing axis b =A*(1+hh), base unchanged.
def build_G_diag(kind,hh):
 GM=G0.copy()
 if kind=='x_plus': GM[5,5]*=(1+hh)**2
 elif kind=='x_minus': GM[8,8]*=(1+hh)**2
 elif kind=='y_space': GM[2,2]*=(1+hh)**2
 elif kind=='y_time': GM[0,0]*=(1+hh)**2 # negative magnitude => factor
 elif kind=='scale_plus':
  for i in [3,4,5]: GM[i,i]*=(1+hh)**2
 elif kind=='scale_minus':
  for i in [6,7,8]: GM[i,i]*=(1+hh)**2
 return GM
for kind in ['x_plus','x_minus','y_space','y_time','scale_plus','scale_minus']:
 Gp=build_G_diag(kind,h); Gm=build_G_diag(kind,-h)
 Kp,Cp,Rp=make_K(Gp,F0); Km,Cm,Rm=make_K(Gm,F0)
 dD=(D_stack(Kp,Cp)-D_stack(Km,Cm))/(2*h)
 Rlist.append(projR(dD)); names.append(('m',kind)); print("metric",kind,"time",round(time.time()-t0,2))
# cross terms among axes: space {2,5,8}, time {0,5,8}; add both sets maybe
cross_pairs=[(2,5),(2,8),(5,8),(0,5),(0,8)]
# also maybe cross R2? no
for pair in cross_pairs:
 Gp=G0.copy(); Gm=G0.copy(); ia,ib=pair
 Gp[ia,ib]=Gp[ib,ia]=h; Gm[ia,ib]=Gm[ib,ia]=-h
 Kp,Cp,Rp=make_K(Gp,F0); Km,Cm,Rm=make_K(Gm,F0)
 dD=(D_stack(Kp,Cp)-D_stack(Km,Cm))/(2*h)
 Rlist.append(projR(dD)); names.append(('cross',pair)); print("cross",pair,"proj",np.linalg.norm(Rlist[-1]),"time",round(time.time()-t0,2))
Big=np.array(Rlist); Mat=np.vstack([Big.real.T,Big.imag.T])
U2,s2,Vh2=np.linalg.svd(Mat,full_matrices=True)
print("top",s2[:5]); print("bottom",s2[-10:])
maxs=s2[0]
for tol in [1e-5,1e-6,1e-7,1e-8,1e-9]:
 rank2=np.sum(s2>tol*maxs); print("tol",tol,"rank",rank2,"null",len(names)+0-rank2)
# print smallest vectors
for k in range(1,6):
 vec=Vh2[-k]
 print("small",k,"s",s2[-k],[(names[i],round(vec[i],3)) for i in range(len(names)) if abs(vec[i])>1e-3])
np.savez('work/linear_general.npz',Vh=Vh2,s2=s2,names=np.array([str(n) for n in names],dtype=object))
