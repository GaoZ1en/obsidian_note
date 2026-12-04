# Run with SageMath's Python: sage -python checks.py
from sage.all import QQ, AA, matrix, identity_matrix
from itertools import combinations

n = 11
basis = [{(i,): AA(1)} for i in range(n)]
I = tuple(range(n))

def add(*ff):
    out = {}
    for f in ff:
        for ix,v in f.items():
            out[ix] = out.get(ix, 0) + v
    return {ix:v for ix,v in out.items() if v != 0}

def sm(c,f):
    return add({ix:c*v for ix,v in f.items()})

def w2(f,g):
    out = {}
    for a,v in f.items():
        for b,u in g.items():
            if set(a).isdisjoint(b):
                ix = tuple(sorted(a+b))
                s = (-1)**sum(i>j for i in a for j in b)
                out[ix] = out.get(ix,0)+s*v*u
    return add(out)

def w(*ff):
    out = {():AA(1)}
    for f in ff:
        out = w2(out,f)
    return out

def ins(i,f):
    return add({ix[:ix.index(i)]+ix[ix.index(i)+1:]:(-1)**ix.index(i)*v
                for ix,v in f.items() if i in ix})

def d(f,de):
    return add(*(sm((-1)**j*v,w(*(basis[i] for i in ix[:j]),de[k],
                                  *(basis[i] for i in ix[j+1:])))
                 for ix,v in f.items() for j,k in enumerate(ix) if de[k]))

def minor(inv,a,b):
    if len(a)==1:
        return inv[a[0],b[0]]
    return inv.matrix_from_rows_and_columns(a,b).det()

def duality(g):
    inv = g.inverse()
    cache = {}
    def m(a,b):
        if (a,b) not in cache:
            cache[a,b] = minor(inv,a,b)
        return cache[a,b]
    def star(f):
        if not f: return {}
        p = len(next(iter(f)))
        out = {}
        for a in combinations(I,p):
            v = sum(m(a,b)*u for b,u in f.items())
            if v:
                b = tuple(i for i in I if i not in a)
                out[b] = (-1)**sum(i-j for j,i in enumerate(a))*v
        return sm(abs(g.det()).sqrt(),out)
    def ip(f,h):
        return sum((v*u*m(a,b) for a,v in f.items() for b,u in h.items()), AA(0))
    return star,ip

def eom(label,F,de,g,ric):
    star,ip = duality(g)
    assert d(F,de)=={},label+' Bianchi'
    assert add(d(star(F),de),sm(AA(1)/2,w(F,F)))=={},label+' Maxwell'
    ff = [ins(i,F) for i in I]
    norm = ip(F,F)
    rhs = matrix(AA,n,n,lambda i,j: ip(ff[i],ff[j])/2-norm*g[i,j]/6)
    assert ric==rhs,(label,ric-rhs)
    print(label+': Bianchi, Maxwell and every Einstein component passed')

e = basis
J = [w(e[i],e[i+1]) for i in (0,3,6)]
p = [e[i] for i in (2,5,8)]
V = [w(j,h) for j,h in zip(J,p)]
y,x = e[9:11]
lam = [-1,1,1]
a = list(map(AA,[5,3,4]))

def diagonal(entries):
    g = matrix(AA,n,n)
    for i,v in enumerate(entries): g[i,i] = v
    return g

for E in [1,-1]:
    c = AA(QQ(3)/4 if E==1 else QQ(3)/5)
    r = (1-E*c*c).sqrt()
    sig = [-1,1,E,1,1,1,1,1,1,1,1] if E==1 else [1,1,E,1,1,1,1,1,1,1,1]
    g = diagonal(sig)
    k = [r*E*a[0],r*a[1],r*a[2]]
    de = [{} for _ in I]
    for i in range(3): de[3*i+2]=sm(k[i],J[i])
    F = add(*(sm(a[i],w(V[i],y)) for i in range(3)),sm(c/r,d(w(*p),de)))
    ric_diag = []
    for i in range(3):
        ric_diag += [sig[3*i+j]*lam[i]*(a[i]**2-k[i]**2/2) for j in (0,1)]
        ric_diag += [sig[3*i+2]*lam[i]*k[i]**2/2]
    eom('Non-null epsilon='+str(E),F,de,g,diagonal(ric_diag+[0,0]))

t,b = AA(3)/4,AA(2)/3
s = 1/(1+t*t)
a0 = a[0]
k = a[1:]
ai = [a0]+[v/s.sqrt() for v in k]
delta = -a0/s.sqrt()
P = -t*a0
ell = add(e[0],e[1]); chi = sm(-1,w(ell,e[2]))
de = [{} for _ in I]
de[0]=sm(delta,chi)
for i in (1,2): de[3*i+2]=sm(k[i-1],J[i])
U=w(p[1],p[2]); W=d(U,de)
F1=add(*(sm(ai[i],w(V[i],y)) for i in range(3)),sm(-t,w(x,W)),sm(P,w(J[1],J[2])))
F2=add(F1,sm(b,add(d(w(ell,U),de),sm(P,w(chi,y,x)))))
g1 = diagonal([-1]+[1]*10)
rdiag=[-delta**2*g1[i,i]/2 for i in range(3)]
for i in (1,2):
    rdiag += [ai[i]**2-k[i-1]**2/2]*2+[k[i-1]**2/2]
R1=diagonal(rdiag+[0,0])
eom('Round-AdS intermediate',F1,de,g1,R1)
l = matrix(AA,n,1,[1,1]+[0]*9); ll=l*l.transpose()
g2=g1-b*b*ll
R2=R1+AA(3)/2*b*b*delta**2*ll
eom('Null branch',F2,de,g2,R2)
star,_=duality(g2)
lamx=add(sm(-t,U),sm(-b*P/delta,w(ell,y)))
assert ins(10,F2)==d(lamx,de)
qstar=add(ins(10,star(F2)),sm(-1,w(lamx,F2)))
assert not d(qstar,de) and qstar[(3,4,5,6,7,8)]==-(1+t*t)*a0
print('Null branch: improved electric density passed')

# Tilted example: use seed frames, with G^(1/3) factored into gbar.
for E in [1,-1]:
    u,gamma=AA(2)/3,AA(1)/3
    G=1/(1+E*(1+u*u)*gamma*gamma)
    scale=G**(-QQ(1)/3)
    sig=[-1,1,1]+[1]*8 if E==1 else [1,1,-1]+[1]*8
    k=[E*a[0],a[1],a[2]]
    de=[{} for _ in I]
    for i in range(3): de[3*i+2]=sm(k[i],J[i])
    A=(u*u+G)/(1+u*u); C=u*(G-1)/(1+u*u)
    D=(1+G*u*u)/(1+u*u)
    gbar=diagonal(sig); gbar[2,2]=E*G; gbar[8,8]=G
    gbar[5,5]=A; gbar[5,10]=gbar[10,5]=C; gbar[10,10]=D
    F0=add(*(sm(a[i],w(V[i],y)) for i in range(3)))
    F=add(F0,sm(gamma*u*a[1],w(J[0],J[2])),
          sm(gamma*G*E,d(w(p[0],add(p[1],sm(u,x)),p[2]),de)))
    R=matrix(AA,n,n)
    for i,h in enumerate([G,A,G]):
        for j in [3*i,3*i+1]: R[j,j]=sig[j]*lam[i]*a[i]**2*(1-h/2)
        j=3*i+2; R[j,j]=sig[j]*lam[i]*h*h*a[i]**2/2
    row=R[5,5]; R[5,10]=R[10,5]=C/A*row; R[10,10]=(C/A)**2*row
    eom('Tilted epsilon='+str(E),F,de,scale*gbar,R)
    star,_=duality(scale*gbar)
    lam_x=sm(gamma*G*E*u,w(p[0],p[2]))
    assert ins(10,F)==d(lam_x,de)
    q=add(ins(10,star(F)),sm(-1,w(lam_x,F)))
    assert q[(3,4,5,6,7,8)]==-a[0] and not d(q,de)

# Independent exact Clifford checks in the complexified 32-dimensional module.
from sage.all import QuadraticField
from functools import reduce
Cfield = QuadraticField(-1,'j'); j = Cfield.gen()
I2 = identity_matrix(Cfield,2)
Z2 = matrix(Cfield,[[1,0],[0,-1]])
X2 = matrix(Cfield,[[0,1],[1,0]])
Y2 = matrix(Cfield,[[0,-j],[j,0]])
I32 = identity_matrix(Cfield,32)
G_E = [reduce(lambda A,B:A.tensor_product(B),[Z2]*k+[P]+[I2]*(4-k))
       for k in range(5) for P in [X2,Y2]]
G_E.append(reduce(lambda A,B:A.tensor_product(B),[Z2]*5))

def cliff(timelike):
    up=G_E[:]; up[timelike]=j*up[timelike]
    if reduce(lambda A,B:A*B,up)==I32: up[10]=-up[10]
    assert reduce(lambda A,B:A*B,up)==-I32
    return up

def comm(A,B): return A*B-B*A

def gp(*tt): return reduce(lambda A,B:A*B,tt,I32)

for E,c,r,timelike in [(1,QQ(3)/5,QQ(4)/5,0),(-1,QQ(3)/4,QQ(5)/4,2)]:
    up=cliff(timelike); X,Y=up[9:11]; P=up[2:9:3]
    T=gp(*P); H=X*T
    U=[up[i]*up[i+1] for i in [0,3,6]]; V=[p*u for p,u in zip(P,U)]
    A=5*V[0]+3*V[1]+4*V[2]; Q=r*I32+X-c*T; S=X+c*T-r*I32
    Mx=A*(2*I32-c*H)/12
    q=matrix(Cfield,A.right_kernel().basis()).transpose()
    for k,ai in enumerate([5,3,4]):
        p,u=P[k],U[k]; W=p*up[3*k+1]; sig=E if k==0 else 1
        Mp=-ai*u*Q/4+sig*p*A*(X-2*c*T)/12
        assert comm(Mx,Mp)==-ai*u*A*((4-E*c*c)*X+3*c*T)/72
        assert (comm(Mp,ai*W*S/4)+ai**2*u*W*S*Q/16)*q==0
    assert A*A==0 and A.stack(Q).right_kernel().dimension()==8
    print('Non-null epsilon='+str(E)+': Clifford curvature and projector rank passed')

up=cliff(0); X,Y=up[9:11]
U=gp(*up[:3]); V=(3*gp(*up[3:6])+4*gp(*up[6:9]))/5
T=Y*up[5]*up[8]; H=X*T; J=V*U; D=J*X
r,c=QQ(4)/5,QQ(3)/5
L=V*(X+c*T)-2*r*U*X+c*U*H
Lstar=V*(X+c*T)+2*r*U*X+c*U*H
R=Lstar*L-9*I32
assert R==2*(-2*I32-c*c*(I32+D)+c*(I32-D)*H+2*r*J)
assert R.right_kernel().dimension()==8
print('Round-AdS intermediate: AdS Clifford curvature and projector rank passed')

# Null supercurvature: exact rank lower bound via reduction modulo 101.
# All coefficients in this calculation are rational (no AA objects are used).
from sage.all import GF
K = GF(101)
def modr(v):
    q=QQ(v)
    return K(q.numerator())/K(q.denominator())
up = [M.apply_map(lambda z: modr(z[0])+10*modr(z[1]), K) for M in cliff(0)]
Id = identity_matrix(K,32)
zero = 0*Id
signs = [-1]+[1]*10
GG = {indices:reduce(lambda A,B:A*B,[up[i] for i in indices],Id)
      for k in (2,3,4) for indices in combinations(I,k)}

def slash_mod(form):
    return sum((modr(v)*GG[ix] for ix,v in form.items()), zero)

def null_supercurv(delta,b):
    # Temporarily use rational one-forms in the same index ordering as above.
    e = [{(i,):QQ(1)} for i in I]
    out = {():QQ(1)}
    def wr(*ff): return reduce(w2,ff,out)
    Jp,Jm=wr(e[3],e[4]),wr(e[6],e[7])
    ell=add(e[0],e[1]); chi=sm(-1,wr(ell,e[2]))
    de=[sm(-delta,wr(e[1],e[2])),sm(-delta,wr(e[0],e[2])),sm(delta,wr(e[0],e[1]))]
    for i,f in [(3,QQ(3)),(6,QQ(4))]:
        q=(QQ(5)/4)**2*f
        de.extend([sm(q,wr(e[i+1],e[i+2])),sm(q,wr(e[i+2],e[i])),sm(f,wr(e[i],e[i+1]))])
    de.extend([{},{}]); t=QQ(3)/4; h=-t*5
    U=wr(e[5],e[8]); W=d(U,de)
    F1=add(sm(5,wr(*e[:3],e[9])),sm(QQ(15)/4,wr(*e[3:6],e[9])),
           sm(5,wr(*e[6:9],e[9])),sm(-t,wr(e[10],W)),sm(h,wr(Jp,Jm)))
    F=add(F1,sm(b,add(d(wr(ell,U),de),sm(h,wr(chi,e[9],e[10])))))
    change = e[:]
    dh=de[:]
    for i,l in [(0,-1),(1,1)]:
        change[i]=add(e[i],sm(b*b*l/2,ell)); dh[i]=add(de[i],sm(-b*b*l/2,d(ell,de)))
    def in_new(form):
        return add(*(sm(v,wr(*(change[i] for i in ix))) for ix,v in form.items()))
    F=in_new(F); dh=list(map(in_new,dh))
    def C(a,i,j):
        if i==j: return K(0)
        if i>j: return -C(a,j,i)
        return -modr(dh[a].get((i,j),0))
    slash=slash_mod(F)
    S=[]
    for a in I:
        spin=zero
        for i,j in combinations(I,2):
            connection=(signs[j]*C(j,a,i)-signs[a]*C(a,i,j)+signs[i]*C(i,j,a))/2
            spin -= connection*GG[(i,j)]/2
        S.append(spin+(signs[a]*up[a]*slash-3*slash_mod(ins(a,F)))/12)
    R=[comm(S[i],S[j])-sum((C(a,i,j)*S[a] for a in I),zero)
       for i,j in combinations(I,2)]
    return reduce(lambda A,B:A.stack(B),R).rank()

assert null_supercurv(-QQ(25)/4,QQ(1))==28
assert null_supercurv(+QQ(25)/4,QQ(1))==24
assert null_supercurv(-QQ(25)/4,QQ(0))==24
print('Null branch: modular supercurvature rank witnesses 28 (active), 24 (inactive and intermediate) passed')
