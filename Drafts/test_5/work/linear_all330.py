import sys; sys.path.append('work')
import numpy as np,time
from itertools import combinations
from linear_general import make_K,D_stack,F0,G0,A,W,Ucol,projR,h,K0,C0
from kse import F_to_Q
forms=list(combinations(range(11),4))
Rlist=[]; names=[]; t0=time.time()
Qforms=[F_to_Q({key:1.0},'5antisym',-8.0) for key in forms]
print("Qforms precomp",round(time.time()-t0,2))
for j in range(len(forms)):
 dQ=Qforms[j]
 dD=[]
 for a in range(11):
  for b in range(a+1,11):
   lhs=dQ[a]@K0[b]+K0[a]@dQ[b]-(dQ[b]@K0[a]+K0[b]@dQ[a])
   rhs=sum(C0.get((a,b,c),0)*dQ[c] for c in range(11))
   dD.append(lhs+rhs)
 Rlist.append(projR(np.vstack(dD))); names.append(('f',forms[j]))
print("flux done",round(time.time()-t0,2))
# diag and cross metric params same as before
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
 return GM
for kind in ['x_plus','x_minus','y_space','y_time','scale_plus','scale_minus']:
 Gp=build_G_diag(kind,h); Gm=build_G_diag(kind,-h)
 Kp,Cp,_=make_K(Gp,F0); Km,Cm,_=make_K(Gm,F0)
 dD=(D_stack(Kp,Cp)-D_stack(Km,Cm))/(2*h)
 Rlist.append(projR(dD)); names.append(('m',kind))
pairs=[]
for X,Y in [(range(0,3),range(3,6)),(range(0,3),range(6,9)),(range(3,6),range(6,9))]:
 for i in X:
  for j in Y: pairs.append((i,j))
for pair in pairs:
 Gp=G0.copy();Gm=G0.copy();ia,ib=pair; Gp[ia,ib]=Gp[ib,ia]=h;Gm[ia,ib]=Gm[ib,ia]=-h
 Kp,Cp,_=make_K(Gp,F0);Km,Cm,_=make_K(Gm,F0)
 dD=(D_stack(Kp,Cp)-D_stack(Km,Cm))/(2*h)
 Rlist.append(projR(dD)); names.append(('cross',pair))
print("total params",len(Rlist),"time",round(time.time()-t0,2))
# Build Gram of real constraint columns: c real, sum c_p R_p=0 complex
m=len(Rlist); D=len(Rlist[0]); print("m,D",m,D)
Gram=np.zeros((m,m))
for p in range(m):
 rp=Rlist[p]
 for q in range(p,m):
  val=np.vdot(rp,Rlist[q]).real
  Gram[p,q]=Gram[q,p]=val
# Note condition sum c R=0 -> c in null of real Gram? Gram=Re⟨R_p,R_q⟩. yes if complex sum zero iff real Gram c=0 and symplectic? Real and imag constraints Gram_real=Re(R^H R); Gram_imag? Re⟨R_p,R_q⟩=Σ(Re_p Re_q+Im_p Im_q). For complex sum zero, both Re sum and Im sum zero -> norm squared = c^T Gram c? Σ|Σ c_p R_p|² = c^T Gram c, positive semidefinite; zero iff sum=0. Good!
w,V=np.linalg.eigh(Gram)
print("eig bottom",w[:10])
for tol in [1e-10,1e-8,1e-6]:
 print("tol",tol,"null",np.sum(w<tol*np.max(w)))
idx=np.where(w<1e-8*np.max(w))[0]
for ii in idx[:10]:
 vec=V[:,ii]; print("null s",w[ii],[(names[i],round(vec[i],3)) for i in range(m) if abs(vec[i])>1e-3])
np.savez('work/linear_all330.npz',w=w,V=V,names=np.array([str(n) for n in names],dtype=object))
