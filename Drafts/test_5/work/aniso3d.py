from sage.all import *
exec(open('work/geom3d.py').read().split("if __name__")[0])

a,b=var('a b')
Csu={}
for (ia,ib,ic,v) in [(0,1,2,1),(1,2,0,1),(2,0,1,1)]:
    Csu[(ia,ib,ic)]=v; Csu[(ia,ic,ib)]=-v
Csl={}
for (ia,ib,ic,v) in [(0,1,2,-1),(1,2,0,1),(2,0,1,1)]:
    Csl[(ia,ib,ic)]=v; Csl[(ia,ic,ib)]=-v
print("SU2 squashed A=(a,a,b):")
G=diagonal_matrix(SR,[a**2,a**2,b**2])
print(geom3d(G,Csu))
print("SU2 A=(a,b,a):")
G=diagonal_matrix(SR,[a**2,b**2,a**2])
print(geom3d(G,Csu))
print("SL2 A=(b,a,a) timelike singled:")
G=diagonal_matrix(SR,[-b**2,a**2,a**2])
print(geom3d(G,Csl))
print("SL2 A=(a,a,b) spacelike singled:")
G=diagonal_matrix(SR,[-a**2,a**2,b**2])
print(geom3d(G,Csl))
