import sys; sys.path.append('work')
import numpy as np,itertools,time
from itertools import combinations
from kse import K_matrices_from_factors
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
Csl={}
for (a,b,c,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(a,b,c)]=v; Csl[(a,c,b)]=-v
def factors_round():
 return [dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=[0.5]*3),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=[2**.5/2]*3),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=[2**.5/2]*3)]
def weight(tup):
 w1=sum(1 if i==3 else -1 if i==4 else 0 for i in tup)
 w2=sum(1 if i==6 else -1 if i==7 else 0 for i in tup)
 return (w1,w2)
factors=factors_round()
F0={(0,1,2,9):2.0,(3,4,5,9):2/2**.5,(6,7,8,9):2/2**.5}
K0,C0,eta=K_matrices_from_factors(factors,F0,'5antisym')
def D_stack(K,Cfull):
 Ds=[]
 for a in range(11):
  for b in range(a+1,11):
   lhs=K[a]@K[b]-K[b]@K[a]; rhs=-sum(Cfull.get((a,b,c),0)*K[c] for c in range(11)); Ds.append(lhs-rhs)
 return np.vstack(Ds)
D0=D_stack(K0,C0)
U,s,Vh=np.linalg.svd(D0,full_matrices=True); rank=np.sum(s>1e-7); W=Vh[rank:].conj().T; Ucol=U[:,:rank]
forms=[f for f in combinations(range(11),4) if weight(f)==(0,0)]
print("num forms",len(forms))
def Fdict_from_c(c):
 fd=dict(F0)
 for j,val in enumerate(c):
  if val==0: continue
  key=forms[j]; fd[key]=fd.get(key,0.0)+val
 return fd
h=1e-5; t0=time.time(); Rlist=[]; names=[]
def delta_D_param(is_flux,j=None,mname=None):
    # central difference
    def make(hh):
        if is_flux:
            cp=np.zeros(len(forms)); cm=np.zeros(len(forms)); cp[j]=hh; cm[j]=-hh
            Kp,Cp,_=K_matrices_from_factors(factors,Fdict_from_c(cp),'5antisym')
            Km,Cm,_=K_matrices_from_factors(factors,Fdict_from_c(cm),'5antisym')
            return Kp,Cp,Km,Cm
        else:
            fp=[dict(f) for f in factors]; fm=[dict(f) for f in factors]
            for f in fp: f['A']=list(f['A'])
            for f in fm: f['A']=list(f['A'])
            def apply(fac,hh):
                if mname=='x_plus': fac[1]['A']=[2**.5/2,2**.5/2,(1+hh)*2**.5/2]
                elif mname=='x_minus': fac[2]['A']=[2**.5/2,2**.5/2,(1+hh)*2**.5/2]
                elif mname=='y_space': fac[0]['A']=[0.5,0.5,(1+hh)*0.5]
                elif mname=='y_time': fac[0]['A']=[(1+hh)*0.5,0.5,0.5]
            apply(fp,hh); apply(fm,-hh)
            Kp,Cp,_=K_matrices_from_factors(fp,F0,'5antisym')
            Km,Cm,_=K_matrices_from_factors(fm,F0,'5antisym')
            return Kp,Cp,Km,Cm
    Kp,Cp,Km,Cm=make(h)
    Dp=D_stack(Kp,Cp); Dm=D_stack(Km,Cm)
    return (Dp-Dm)/(2*h)
for j in range(len(forms)):
 dD=delta_D_param(True,j); Y=dD@W; R=Y-Ucol@(Ucol.conj().T@Y)
 Rlist.append(R.flatten()); names.append(('f',j))
for val in ['x_plus','x_minus','y_space','y_time']:
 dD=delta_D_param(False,mname=val); Y=dD@W; R=Y-Ucol@(Ucol.conj().T@Y)
 Rlist.append(R.flatten()); names.append(('m',val))
 print("metric",val,"proj",np.linalg.norm(R))
Big=np.array(Rlist) # m x 16896
Mat=np.vstack([Big.real.T,Big.imag.T])
U2,s2,Vh2=np.linalg.svd(Mat,full_matrices=True)
maxs=s2[0]; print("top",s2[:5],"bottom",s2[-15:])
for tol in [1e-5,1e-6,1e-7,1e-8,1e-9]:
 rank2=np.sum(s2>tol*maxs); print("tol ratio",tol,"rank",rank2,"null",len(s2)-rank2)
tol=1e-8*maxs; rank2=np.sum(s2>tol)
ns=Vh2[rank2:].T
for j in range(ns.shape[1]):
 col=ns[:,j]; print("dir",j,[(names[i],round(col[i],3)) for i in range(len(names)) if abs(col[i])>1e-4][:40])
np.savez('work/linear_deform78.npz',ns=ns,s2=s2,Vh=Vh2,names=np.array([str(n) for n in names],dtype=object))
vec=Vh2[-1]; print('smallest vector',[(names[i],round(vec[i],3)) for i in range(len(names)) if abs(vec[i])>1e-3])
