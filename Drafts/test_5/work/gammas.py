import numpy as np

I2=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],dtype=complex)
Y=np.array([[0,-1j],[1j,0]],dtype=complex)
Z=np.array([[1,0],[0,-1]],dtype=complex)
I=np.eye(2,dtype=complex)

def kron_list(mats):
    out=np.array([[1]],dtype=complex)
    for m in mats:
        out=np.kron(out,m)
    return out

# Euclidean 10 Hermitian gammas on 32 dim via Jordan-Wigner
# Standard: gamma_{2k} = Z^{⊗(k-1)} ⊗ X ⊗ I^{⊗(4-k)}? Use groups of 5 qubits.
# Let's construct ten anticommuting Hermitian 32x32 matrices using tensor products of Pauli with Z strings.
def euclid_gammas(n=10):
    # n=2m, dim 2^m
    m=n//2
    gammas=[]
    for k in range(m):
        # A = Z ... Z (k times) X I...
        # B = Z ... Z (k times) Y I...
        pref=[Z]*k
        rest=[I]*(m-k-1)
        ax=kron_list(pref+[X]+rest)
        ay=kron_list(pref+[Y]+rest)
        gammas.append(ax)
        gammas.append(ay)
    return gammas

G10=euclid_gammas(10)
# check
for i in range(10):
    assert np.allclose(G10[i]@G10[i],np.eye(32))
    for j in range(i+1,10):
        assert np.allclose(G10[i]@G10[j]+G10[j]@G10[i],0)
# Timelike gamma: product of all 10 Euclidean gamma? Need anticommuting and square -1
P=np.eye(32,dtype=complex)
for g in G10:
    P=P@g
print("P^2:", np.allclose(P@P,-np.eye(32)), "anticomm:", np.allclose(P@G10[0]+G10[0]@P,0))
# So use Gamma[0]=P (square -1), Gamma[1..10]=G10[0..9]
Gamma=[P]+G10
eta=np.diag([-1.0]+[1.0]*10)
# verify {Gamma[a],Gamma[b]}=2eta_ab
for a in range(11):
    for b in range(11):
        assert np.allclose(Gamma[a]@Gamma[b]+Gamma[b]@Gamma[a], 2*eta[a,b]*np.eye(32))
print("Clifford ok")

def solve_spin_conn(metric,C):
    # metric 3x3 numpy, C dict (a,b,c)
    # unknowns w_{a b c} with a<b lower antisym; solve linear system
    n=3
    idx={}
    cnt=0
    for a in range(n):
        for b in range(a+1,n):
            for c in range(n):
                idx[(a,b,c)]=cnt; cnt+=1
    # omega_{a b c}; antisym a,b
    def omvec(a,b,c):
        if a==b: return None
        if a<b: return idx[(a,b,c)]
        else: return -idx[(b,a,c)] # handle sign separately
    # Build matrix equations for omega^a_{b c}-omega^a_{c b}=C^a_bc, omega^a_bc=gi[a,d] omega_{d b c}
    gi=np.linalg.inv(metric)
    # We'll represent each unknown as row vector length cnt
    def coeff_om(a,b,c):
        # returns vector for omega_{a b c}
        v=np.zeros(cnt)
        if a==b: return v
        if a<b: v[idx[(a,b,c)]]=1
        else: v[idx[(b,a,c)]]=-1
        return v
    rows=[]; rhs=[]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                v=np.zeros(cnt)
                # sum_d gi[a,d](omega_{d b c}-omega_{d c b})
                for d in range(n):
                    v += gi[a,d]*(coeff_om(d,b,c)-coeff_om(d,c,b))
                rows.append(v); rhs.append(C.get((a,b,c),0.0))
    sol=np.linalg.lstsq(np.array(rows),np.array(rhs),rcond=None)[0]
    # omega_{a b c}
    Om=np.zeros((n,n,n))
    for a in range(n):
        for b in range(n):
            for c in range(n):
                if a==b: continue
                if a<b: Om[a,b,c]=sol[idx[(a,b,c)]]
                else: Om[a,b,c]=-sol[idx[(b,a,c)]]
    # omega^a_{b c}=gi[a,d]Om[d,b,c]
    Omup=np.einsum('ad,dbc->abc',gi,Om)
    # Ricci R_{b d}= sum_a R^a_{b a d}; compute curvature
    def Rup(a,b,c,d):
        val=sum(Omup[a,b,e]*C.get((e,c,d),0) for e in range(n))
        val+=sum(Omup[a,e,c]*Omup[e,b,d]-Omup[a,e,d]*Omup[e,b,c] for e in range(n))
        return val
    Ric=np.zeros((n,n))
    for b in range(n):
        for d in range(n):
            Ric[b,d]=sum(Rup(a,b,a,d) for a in range(n))
    return Om,Omup,Ric
