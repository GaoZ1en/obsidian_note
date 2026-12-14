import numpy as np
from gammas import Gamma,eta
Gup=[eta[a,a]*Gamma[a] for a in range(11)]
def solve_spin_conn_n(metric,C):
    n=metric.shape[0]
    gi=np.linalg.inv(metric)
    idx={}; cnt=0
    for a in range(n):
        for b in range(a+1,n):
            for c in range(n): idx[(a,b,c)]=cnt;cnt+=1
    A=np.zeros((n*n*n,cnt)); rhs=np.zeros(n*n*n)
    def coeff(a,b,c):
        v=np.zeros(cnt)
        if a==b:return v
        if a<b:v[idx[(a,b,c)]]=1
        else:v[idx[(b,a,c)]]=-1
        return v
    row=0
    for a in range(n):
        for b in range(n):
            for c in range(n):
                v=np.zeros(cnt)
                for d in range(n):
                    if gi[a,d]!=0: v+=gi[a,d]*(coeff(d,b,c)-coeff(d,c,b))
                A[row]=v; rhs[row]=C.get((a,b,c),0.0);row+=1
    sol,_,_,_=np.linalg.lstsq(A,rhs,rcond=None)
    Om=np.zeros((n,n,n))
    for a in range(n):
        for b in range(n):
            if a==b:continue
            for c in range(n):
                Om[a,b,c]=sol[idx[(a,b,c)]] if a<b else -sol[idx[(b,a,c)]]
    Omup=np.einsum('ad,dbc->abc',gi,Om)
    return Om,Omup
def build_slice_K(radii,k,fluxdict):
    """
    radii: A_sigma (radius of unit curvature AdS2/dS2), Bplus radius, Bminus radius (these are e^{A}, e^{B}).
    k=-1 AdS2 C^{(0)}_{01}=1; k=+1 dS2 C^{(1)}_{01}=1; k=0 flat no factor (use 2d flat but then isometry? we'll handle later)
    returns K for all 11 indices? Only slice indices list.
    fluxdict: Fdict in orthonormal global frame including normal index2 etc.
    """
    A0,Bp,Bm=radii
    # structures in orthonormal coframe for each factor
    Cfull={}
    # factor0 n=2 off0 metric [-1,1], base C c^0_01=1 for AdS2, or c^1_01=1 for dS2. Scaling A_sigma: Corth = A0/(A0*A0)=1/A0 * c.
    C2={}
    if k==-1:
        C2[(0,0,1)]=1/A0; C2[(0,1,0)]=-1/A0
    elif k==1:
        C2[(1,0,1)]=1/A0; C2[(1,1,0)]=-1/A0
    # sphere structures scaled: base Csu with A=B/2 (since unit S3 radius1 uses A=1/2)
    Csu={}
    for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
        Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
    def sphereC(off,R):
        d={}
        for (a,b,c),v in Csu.items():
            d[(off+a,off+b,off+c)]=0.5/R*v # A=R/2, A_a/(A_b A_c)= (R/2)/(R/2)^2=2/R? Wait base C; A=R/2 => A/(A*A)=1/A=2/R. times v. so 2/R not .5/R
        return d
    # fix factor 2/R
    def sphereC(off,R):
        d={}
        for (a,b,c),v in Csu.items(): d[(off+a,off+b,off+c)]=(2.0/R)*v
        return d
    Cfull.update(C2); Cfull.update(sphereC(3,Bp)); Cfull.update(sphereC(6,Bm))
    K=[np.zeros((32,32),dtype=complex) for _ in range(11)]
    # factor0 spin conn n2
    if k!=0:
        Om,Omup=solve_spin_conn_n(np.diag([-1.,1.]),C2)
        for c in range(2):
            for a in range(2):
                for b in range(2):
                    if a!=b and abs(Om[a,b,c])>1e-14:
                        K[c]+=(1/4)*Om[a,b,c]*(Gup[a]@Gup[b])
    else:
        # flat Sigma2 use trivial frame Kspin=0 (only valid for R1,1)
        pass
    # sphere factors n3
    for off,R in [(3,Bp),(6,Bm)]:
        Csp=sphereC(off,R); # local C
        Clocal={(a-off,b-off,c-off):v for (a,b,c),v in Csp.items()}
        Om,Omup=solve_spin_conn_n(np.eye(3),Clocal)
        for c in range(3):
            for a in range(3):
                for b in range(3):
                    if a!=b and abs(Om[a,b,c])>1e-14:
                        K[off+c]+=(1/4)*Om[a,b,c]*(Gup[off+a]@Gup[off+b])
    # flux Q
    from kse import F_to_Q
    Q=F_to_Q(fluxdict,'5antisym',-8.0)
    K=[K[i]+Q[i] for i in range(11)]
    return K,Cfull
def slice_defect_nullity(K,Cfull,slice_idx,tol=1e-7):
    Ds=[]
    for ii in range(len(slice_idx)):
        for jj in range(ii+1,len(slice_idx)):
            a=slice_idx[ii]; b=slice_idx[jj]
            lhs=K[a]@K[b]-K[b]@K[a]
            rhs=-sum(Cfull.get((c,a,b),0)*K[c] for c in range(11))
            D=lhs-rhs
            if np.linalg.norm(D)>tol: Ds.append(D)
    if not Ds: return 32
    s=np.linalg.svd(np.vstack(Ds),compute_uv=False)
    return 32-np.sum(s>tol)
