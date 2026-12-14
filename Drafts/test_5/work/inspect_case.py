import sys; sys.path.append('work')
import numpy as np
from search_fixed_metric import build_closed_U1, setup_residual, Csu, Csl
from scipy.optimize import least_squares
from itertools import combinations
from kse import K_matrices_from_factors, defects_and_solution_dim
l=1.0;rp=rm=2**.5
cases=[('space',0.8,0.8),('space',0.8,1.0),('time',0.8,1.2),('time',1.0,1.2),('time',1.2,1.2),('time',1.5,1.5)]
for ytype,xh,xad in cases:
 Aplus=[rp/2,rp/2,xh*rp/2];Aminus=[rm/2,rm/2,xh*rm/2]
 if ytype=='space': A0=[l/2,l/2,xad*l/2]
 else: A0=[xad*l/2,l/2,l/2]
 factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=A0),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=Aplus),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=Aminus)]
 Vs,Cfull,Ric,eta=build_closed_U1(factors); N=Vs.shape[1]
 res,N=setup_residual(Vs,Cfull,Ric,eta)
 np.random.seed(0); c0=np.random.randn(N)*2
 sol=least_squares(res,c0,method='lm',max_nfev=1000,ftol=1e-12,xtol=1e-12)
 c=sol.x; rn=np.linalg.norm(res(c))
 print("CASE",ytype,xh,xad,"res",rn,"norm",np.linalg.norm(c))
 # Fdict sorted components
 B4=list(combinations(range(11),4)); fd={}
 for i,t in enumerate(B4):
  val=Vs[i]@c
  if abs(val)>1e-7: fd[t]=val
 print("nonzero comps",[(k,round(v,4)) for k,v in fd.items()])
 # Einstein residual check? already
 K,Cf,etaF=K_matrices_from_factors(factors,fd,'5antisym')
 null,D=defects_and_solution_dim(K,Cf)
 print("KSE nullity",null)
