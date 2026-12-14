import sys; sys.path.append('work')
import numpy as np
from search_fixed_metric import build_closed_U1, setup_residual, Csu, Csl
from scipy.optimize import least_squares
from itertools import combinations
from kse import K_matrices_from_factors, defects_and_solution_dim
l=1.0;rp=rm=2**.5
def run_case(ytype,xh,xad,warm=True):
 Aplus=[rp/2,rp/2,xh*rp/2];Aminus=[rm/2,rm/2,xh*rm/2]
 if ytype=='space': A0=[l/2,l/2,xad*l/2]
 else: A0=[xad*l/2,l/2,l/2]
 factors=[dict(off=0,n=3,signs=[-1,1,1],C=Csl,A=A0),dict(off=3,n=3,signs=[1,1,1],C=Csu,A=Aplus),dict(off=6,n=3,signs=[1,1,1],C=Csu,A=Aminus)]
 Vs,Cfull,Ric,eta=build_closed_U1(factors);N=Vs.shape[1]
 res,N=setup_residual(Vs,Cfull,Ric,eta)
 # simple round flux vector in sorted basis at this metric scales? use target comps
 B4=list(combinations(range(11),4)); sid={t:i for i,t in enumerate(B4)}
 v=np.zeros(len(B4))
 # choose flux along x only with coefficients adjusted scales: C0=2/l, Cp=2/rp, Cm=2/rm
 v[sid[(0,1,2,9)]]=2/l; v[sid[(3,4,5,9)]]=2/rp; v[sid[(6,7,8,9)]]=2/rm
 c0=np.linalg.lstsq(Vs,v,rcond=None)[0]
 sol=least_squares(res,c0,method='lm',max_nfev=2000,ftol=1e-12,xtol=1e-12)
 c=sol.x; rn=np.linalg.norm(res(c))
 fd={}
 for i,t in enumerate(B4):
  val=Vs[i]@c
  if abs(val)>1e-7: fd[t]=val
 K,Cf,etaF=K_matrices_from_factors(factors,fd,'5antisym')
 null,D=defects_and_solution_dim(K,Cf)
 return rn,np.linalg.norm(c),null,fd
if __name__=='__main__':
 for ytype in ['space','time']:
  for xad in [0.9,1.0,1.1,1.2]:
   for xh in [0.9,1.0,1.1]:
    rn,norm,null,fd=run_case(ytype,xh,xad)
    print(ytype,"xh",xh,"xad",xad,"res",round(rn,4),"norm",round(norm,3),"null",null)
