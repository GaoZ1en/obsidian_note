import sys; sys.path.append('work')
import numpy as np
from itertools import combinations
from general_geom import transform_C, solve_spin_conn_general, spin_K_from_Om, build_base_C
from gammas import Gamma,eta
from kse import F_to_Q
Gup=[eta[a,a]*Gamma[a] for a in range(11)]
Csu={}
for (a,b,c,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(a,b,c)]=v; Csu[(a,c,b)]=-v
C2sl={(0,0,2):1.0,(0,2,0):-1.0,(1,1,2):-1.0,(1,2,1):1.0,(2,0,1):1.0,(2,1,0):-1.0}
def build_old(f,mu,ap,am,xp,xm):
    G=np.zeros((11,11))
    # AdS block N,K,S
    G[0,1]=G[1,0]=-f; G[1,1]=mu*f; G[2,2]=f
    # spheres diagonal A^2 with A=(a,a,x a)? base Csu; axis local index2
    # ap is base a for sphere; metric entries ap^2,ap^2,(xp ap)^2
    G[3,3]=ap**2;G[4,4]=ap**2;G[5,5]=(xp*ap)**2
    G[6,6]=am**2;G[7,7]=am**2;G[8,8]=(xm*am)**2
    G[9,9]=1;G[10,10]=1
    Cold={}
    for k,v in C2sl.items(): Cold[k]=v
    for off,Cc in [(3,Csu),(6,Csu)]:
        for (a,b,c),v in Cc.items(): Cold[(off+a,off+b,off+c)]=v # base structure; later scaling via orthonormalization handles
    # Wait C_sl/t structure on spheres in coframe with metric A²: our general_geom expects Cbase for coframe and G metric; yes spheres Csu unscaled.
    return G,Cold
# block transform old (N,K,S) -> new (U,S,V)
P=np.array([[1.,0.,1.],[1.,0.,-1.],[0.,1.,0.]])
Tfull=np.eye(11); Tfull[:3,:3]=P
def eigen_ortho(G):
    vals,V=np.linalg.eigh(G)
    idx=np.argsort(vals); vals=vals[idx];V=V[:,idx]
    signs=np.sign(vals)
    M=V@np.diag(1/np.sqrt(np.abs(vals)))
    L=np.linalg.inv(M)
    return M,L,signs
def setup_null(f,mu,ap,am,xp,xm):
    G,Cold=build_old(f,mu,ap,am,xp,xm)
    # transform to new coframe
    Gnew=Tfull.T@G@Tfull
    Cnew=transform_C(Cold,Tfull,np.linalg.inv(Tfull))
    M,L,signs=eigen_ortho(Gnew)
    # old sigma = Tfull sigma_new = Tfull M e
    Pfull=Tfull@M
    Corth=transform_C(Cold,Pfull,np.linalg.inv(Pfull))
    # check Cnew vs Corth? Corth from old directly
    Om,Omup,Ric=solve_spin_conn_general(Corth,np.diag(signs))
    return Pfull,Corth,Ric,signs,G
def transform_F_old_to_orth(Fdict_old,Pfull):
    # Pfull maps old coframe index to orthonormal: sigma_old_a = Pfull[a,A] e^A
    # F=sum_{a<b<c<d} F_abcd sigma_old^a...; component in e: contract Pfull
    # build ordered full tensor? Use loops over 4 indices from Fdict.
    Fout={}
    from itertools import permutations,combinations
    # accumulate all ordered coefficients in old
    oldcomp={}
    for key,val in Fdict_old.items():
        base=list(key)
        for perm in permutations(range(4)):
            inv=sum(1 for i in range(4) for j in range(i+1,4) if perm[i]>perm[j]);sgn=(-1)**inv
            oldcomp[tuple(base[p] for p in perm)]=sgn*val
    # compute sorted orth components via sum over old keys and new assignments; easiest full ordered einsum-ish
    B4=list(combinations(range(11),4)); out={}
    # For each new sorted A<B<C<D, F_{ABCD}=Σ_abcd F_old_abcd P[a,A]P[b,B]P[c,C]P[d,D]
    # only nonzero old keys; loop comps (6*oldkeys) and their image under combinations? We can use antisymmetric multilinearity: sum over old keys sorted only with det minor.
    # Since old F is 4-form, F_new(I)= Σ_{J sorted} F_old(J) det(P[J,I]) where P[J,I]=Pfull rows J cols I.
    from itertools import combinations as comb
    oldkeys=list(Fdict_old.keys())
    for I in comb(range(11),4):
        val=0.0
        for J in oldkeys:
            # determinant 4x4 of Pfull[J,I]
            mat=Pfull[np.ix_(list(J),list(I))]
            val+=Fdict_old[J]*np.linalg.det(mat)
        if abs(val)>1e-13: out[I]=val
    return out
def K_from_orth(Corth,Om,Forth):
    Kspin=spin_K_from_Om(Om)
    Q=F_to_Q(Forth,'5antisym',-8.0)
    return [Kspin[i]+Q[i] for i in range(11)]
def defect_nullity(K,Corth,tol=1e-7):
    Ds=[]
    for a in range(11):
        for b in range(a+1,11):
            lhs=K[a]@K[b]-K[b]@K[a]
            rhs=-sum(Corth.get((c,a,b),0)*K[c] for c in range(11))
            D=lhs-rhs
            if np.linalg.norm(D)>tol: Ds.append(D)
    if not Ds: return 32,None
    s=np.linalg.svd(np.vstack(Ds),compute_uv=False)
    return 32-np.sum(s>tol),s

def lambda_k_matrix(Pblock,k):
    from itertools import combinations
    n=Pblock.shape[0]
    if k==0: return np.array([[1.0]])
    if k>n: return np.zeros((0,0))
    B=list(combinations(range(n),k))
    M=np.zeros((len(B),len(B)))
    for j,J in enumerate(B):
        for i,I in enumerate(B):
            M[i,j]=np.linalg.det(Pblock[np.ix_(list(J),list(I))])
    return M
def transform_vec_blocks(Fold_vec,Pfull):
    from itertools import combinations,product
    blocks=[list(range(0,3)),list(range(3,6)),list(range(6,9)),[9,10]]
    B4=list(combinations(range(11),4)); sid={t:i for i,t in enumerate(B4)}
    Lams=[]
    for bl in blocks:
        Psub=Pfull[np.ix_(bl,bl)]
        Lams.append([lambda_k_matrix(Psub,k) for k in range(len(bl)+1)])
    # subset lists and positions
    subbs=[]; posmaps=[]
    for bl in blocks:
        kk=[]
        for k in range(len(bl)+1):
            lst=[tuple(x) for x in combinations(range(len(bl)),k)]
            kk.append(lst)
        subbs.append(kk)
        posmaps.append([{t:ii for ii,t in enumerate(kk[k])} for k in range(len(bl)+1)])
    out=np.zeros(len(B4))
    for ks in product(*[range(len(blocks[i])+1) for i in range(4)]):
        if sum(ks)!=4: continue
        lists=[subbs[i][ks[i]] for i in range(4)]
        mats=[Lams[i][ks[i]] for i in range(4)]
        # precompute global old index for each combo_old
        oldcombos=list(product(*lists))
        oldvals=[]
        for combo in oldcombos:
            inds=[]
            for i in range(4): inds += [blocks[i][q] for q in combo[i]]
            oldvals.append(Fold_vec[sid[tuple(sorted(inds))]])
        oldvals=np.array(oldvals)
        for combo_new in product(*lists):
            # coefficient matrix product separable
            # build tensor over combo_old product
            val=0.0
            for oi,combo_old in enumerate(oldcombos):
                if oldvals[oi]==0: continue
                coef=1.0
                for i in range(4):
                    row=posmaps[i][ks[i]][combo_new[i]]
                    colcmb=combo_old[i]
                    col=posmaps[i][ks[i]][colcmb]
                    coef*=mats[i][row,col]
                val+=coef*oldvals[oi]
            if abs(val)>0:
                inds=[]
                for i in range(4): inds += [blocks[i][q] for q in combo_new[i]]
                out[sid[tuple(sorted(inds))]]+=val
    return out
