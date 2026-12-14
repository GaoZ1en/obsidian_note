import sys; sys.path.append('work')
import numpy as np
from search_fixed_metric import build_closed_U1, setup_residual, Csu, Csl
from scipy.optimize import least_squares
l=1.0;rp=rm=2**.5
for ytype in ['space','time']:
 for xh in [0.8,1.0,1.2,1.5]:
  for xad in [0.8,1.0,1.2,1.5]:
   if abs(xh-1)<1e-9 and abs(xad-1)<1e-9: continue
   Aplus=[rp/2,rp/2,xh*rp/2];Aminus=[rm/2,rm/2,xh*rm/2]
   if ytype=='space': A0=[l/2,l/2,xad*l/2]
   else: A0=[xad*l/2,l/2,l/2]
   factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=A0),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=Aplus),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=Aminus)]
   Vs,Cfull,Ric,eta=build_closed_U1(factors);N=Vs.shape[1]
   res,N=setup_residual(Vs,Cfull,Ric,eta)
   np.random.seed(0); best=1e9
   c0=np.random.randn(N)*2
   sol=least_squares(res,c0,method='lm',max_nfev=250,ftol=1e-10,xtol=1e-10)
   rn=np.linalg.norm(res(sol.x))
   print(ytype,xh,xad,"best",round(rn,4))
