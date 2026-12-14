import sys; sys.path.append('work')
import numpy as np
from check_solution import M_tensor,F_norm
from null_branch import *
from general_geom import solve_spin_conn_general
eta_full=np.diag([-1.]+[1.]*10)
def eval_null(f,mu,ap,am,xp,xm,cs,k):
 c0,cp,cm=cs
 Fold={(0,1,2,9):c0,(3,4,5,9):cp,(6,7,8,9):cm,(1,2,5,8):k,(1,3,4,8):k,(1,5,6,7):-k}
 P,Corth,Ric,signs,G=setup_null(f,mu,ap,am,xp,xm)
 Forth=transform_F_old_to_orth(Fold,P)
 M=M_tensor(Forth,eta_full); F2=F_norm(Forth,eta_full)
 RHS=(1/12)*(M-(1/12)*eta_full*F2)
 return Ric-RHS,Ric,M,F2,Forth,P,Corth,signs
def resid(x,mu):
 f,ap,am,xp,xm,c0,cp,cm,k=x
 if f<=0 or ap<=0 or am<=0 or xp<=0 or xm<=0: return np.ones(121)*100
 R,*_=eval_null(f,mu,ap,am,xp,xm,(c0,cp,cm),k)
 return R.flatten()
if __name__=='__main__':
 from scipy.optimize import least_squares
 mu=-0.1
 # initial background c old with f=.25 ap=.707: c0=.25 cp=.5 cm=.5
 x0=[0.25,2**.5/2,2**.5/2,1.0,1.0,0.25,0.5,0.5,0.05]
 # bounds positivity via lm no; use trf
 sol=least_squares(lambda x:resid(x,mu),x0,method='lm',max_nfev=2000,ftol=1e-12,xtol=1e-12)
 print("res",np.linalg.norm(resid(sol.x,mu)),"x",np.round(sol.x,4))
 R,Ric,M,F2,Forth,P,Corth,signs=eval_null(sol.x[0],mu,sol.x[1],sol.x[2],sol.x[3],sol.x[4],(sol.x[5],sol.x[6],sol.x[7]),sol.x[8])
 f,ap,am,xp,xm,c0,cp,cm,k=sol.x
 Om,_,_=solve_spin_conn_general(Corth,np.diag(signs))
 K=K_from_orth(Corth,Om,Forth)
 null,s=defect_nullity(K,Corth)
 print("nullity",null,"svals",s[-10:] if s is not None else '')
 print("orth F",[(kk,round(v,4)) for kk,v in Forth.items()])
 print("F2",F2,"Ric diag",np.round(np.diag(Ric),3))
