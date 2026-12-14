import sys; sys.path.append('work')
import numpy as np,time
from itertools import combinations
from linear_general import make_K,D_stack,forms,F0,G0,A,W,Ucol,projR,h,K0,C0
# all cross terms between blocks: A={0,1,2}, B={3,4,5}, C={6,7,8}, plus maybe axes R2? skip R2
pairs=[]
for X,Y in [(range(0,3),range(3,6)),(range(0,3),range(6,9)),(range(3,6),range(6,9)),(range(0,9),range(9,11))]:
 for i in X:
  for j in Y: pairs.append((i,j))
# also diagonal anisotropic kinds already partly; add all diag changes? include x_plus etc maybe
Rlist=[]; names=[]; t0=time.time()
# include only metric params now? Also flux null directions known; include flux 78 to allow compensation. Too slow but okay ~25s flux part dominates? we'll include all forms but make_K flux variation Q change only, reuse spin conn!
# Optimization: for flux variations, Kspin fixed, only Q changes; compute Q basis once.
from kse import F_to_Q
Q0=F_to_Q(F0,'5antisym',-8.0)
Qforms=[]
for key in forms:
 Qforms.append(F_to_Q({key:1.0},'5antisym',-8.0))
for j in range(len(forms)):
 dQ=[(Qforms[j][i]) for i in range(11)]
 dD=[]
 for a in range(11):
  for b in range(a+1,11):
   lhs=dQ[a]@K0[b]+K0[a]@dQ[b]-(dQ[b]@K0[a]+K0[b]@dQ[a])
   # C term: D=[K,K]+C K => + C dK
   rhs=sum(C0.get((a,b,c),0)*dQ[c] for c in range(11))
   dD.append(lhs+rhs)
 Rlist.append(projR(np.vstack(dD))); names.append(('f',forms[j]))
print("flux done",round(time.time()-t0,2))
# diagonal metric kinds
def build_G_diag(kind,hh):
 GM=G0.copy()
 if kind=='x_plus': GM[5,5]*=(1+hh)**2
 elif kind=='x_minus': GM[8,8]*=(1+hh)**2
 elif kind=='y_space': GM[2,2]*=(1+hh)**2
 elif kind=='y_time': GM[0,0]*=(1+hh)**2
 elif kind=='scale_plus':
  for i in [3,4,5]: GM[i,i]*=(1+hh)**2
 elif kind=='scale_minus':
  for i in [6,7,8]: GM[i,i]*=(1+hh)**2
 elif kind=='scale_ads':
  for i in [0,1,2]: GM[i,i]*=(1+hh)**2
 return GM
for kind in ['x_plus','x_minus','y_space','y_time','scale_plus','scale_minus','scale_ads']:
 Gp=build_G_diag(kind,h); Gm=build_G_diag(kind,-h)
 Kp,Cp,_=make_K(Gp,F0); Km,Cm,_=make_K(Gm,F0)
 dD=(D_stack(Kp,Cp)-D_stack(Km,Cm))/(2*h)
 Rlist.append(projR(dD)); names.append(('m',kind))
print("diag done",round(time.time()-t0,2))
for pair in pairs:
 Gp=G0.copy();Gm=G0.copy();ia,ib=pair; Gp[ia,ib]=Gp[ib,ia]=h;Gm[ia,ib]=Gm[ib,ia]=-h
 Kp,Cp,_=make_K(Gp,F0);Km,Cm,_=make_K(Gm,F0)
 dD=(D_stack(Kp,Cp)-D_stack(Km,Cm))/(2*h)
 Rlist.append(projR(dD)); names.append(('cross',pair))
print("cross done",round(time.time()-t0,2))
Big=np.array(Rlist);Mat=np.vstack([Big.real.T,Big.imag.T])
U2,s2,Vh2=np.linalg.svd(Mat,full_matrices=True)
maxs=s2[0];print("top",s2[:5],"bottom",s2[-8:])
for tol in [1e-6,1e-7,1e-8]:
 r=np.sum(s2>tol*maxs);print("tol",tol,"rank",r,"null",len(names)-r)
for k in range(1,6):
 vec=Vh2[-k]; print("small",k,"s",s2[-k],[(names[i],round(vec[i],3)) for i in range(len(names)) if abs(vec[i])>1e-3])
