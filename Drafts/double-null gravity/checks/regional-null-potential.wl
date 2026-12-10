(* Exact pointwise check of the Einstein-Hilbert null pullback and the integration by parts in (4.4).
   Run: wolframscript -file regional-null-potential.wl
   The output sign uses the positive initial-surface density a rho w^r. For the outward
   past face this is -a rho w^r. All displayed densities suppress 16 Pi G.
   The two optical generators K and P obey g(K,P)=-a; r is the transverse optical
   coordinate. No field equations are used. These example metric jets test, not prove,
   the general identity. The source parameter e is not a spacetime coordinate. *)
ClearAll["Global`*"];
z={u,v,x,y}; ang={x,y};
a=3+x+v+2u+e(1+2v-y);
shiftL={1+x+2u,y-v}+e{x-u+2,2y+u+1};
shiftR={y+u+1,x-v}+e{1-v,x+y-2};
q={{2+x+u+e(3+v),1+y+e(2+u)},
   {1+y+e(2+u),3+v+e(1+2x)}};
rho=Sqrt[Det[q]]; qi=Inverse[q]; vol=a rho;
lvec=Join[{0,1},shiftL]; rvec=Join[{1,0},shiftR];
coframe=Join[Transpose[{-shiftR,-shiftL}],IdentityMatrix[2],2];
g={{0,-a,0,0},{-a,0,0,0},{0,0,0,0},{0,0,0,0}}+Transpose[coframe].q.coframe;
gi=-(Outer[Times,lvec,rvec]+Outer[Times,rvec,lvec])/a+ArrayPad[qi,{{2,0},{2,0}}];
hcov=D[g,e]; hup=-D[gi,e]; (* h^{ij} = -delta g^{ij} *)
b=D[Log[a],e]; s=D[Log[rho],e];
der[vec_,f_]:=Sum[vec[[j]] D[f,z[[j]]],{j,4}];
div2[vec_]:=Sum[D[vec[[j]],ang[[j]]],{j,2}];

check[trans_Integer,pt_List]:=Module[
 {k,p,sh,lam,at,idet,gat,iat,hat,gammaR,traceGrad,drift,raw,kap,th,comm,om,chi,
  chDot,spin2,mid,corner,source,outward,imp,checks,j,m,n},
 {k,p,sh,lam}=If[trans==1,{lvec,rvec,shiftL,v},{rvec,lvec,shiftR,u}];
 at[f_]:=f/.Thread[Join[z,{e}]->Join[pt,{0}]];
 gat=at[g]; iat=at[gi]; hat=at[hcov];
 (* Independent coordinate divergence using metric derivatives, including the raised trace gradient. *)
 gammaR=Table[Sum[iat[[trans,j]] at[D[g[[j,n]],z[[m]]]+D[g[[j,m]],z[[n]]]-D[g[[m,n]],z[[j]]]]/2,{j,4}],{m,4},{n,4}];
 traceGrad=Table[Tr[at[D[gi,z[[m]]]].hat + iat.at[D[hcov,z[[m]]]]],{m,4}];
 drift=Sum[at[D[vol hup[[trans,j]],z[[j]]]],{j,4}];
 raw=Simplify[drift+at[vol](Tr[gammaR.at[hup]]-iat[[trans]].traceGrad)];
 (* RHS computed from null data alone. *)
 kap=der[k,Log[a]]; th=(D[rho,lam]+div2[rho sh])/rho;
 comm=Table[der[p,k[[j+2]]]-der[k,p[[j+2]]],{j,2}];
 om=(Table[D[a,ang[[j]]],{j,2}]-q.comm)/(2a);
 chi=Table[(der[k,q[[m,n]]]+Sum[q[[j,n]]D[sh[[j]],ang[[m]]]+q[[m,j]]D[sh[[j]],ang[[n]]],{j,2}])/2,{m,2},{n,2}];
 chDot=Tr[qi.chi.qi.D[q,e]]; spin2=Tr[qi.(chi-th q/2).qi.D[q,e]];
 mid=at[rho(2D[kap,e]-der[k,b]-th b+2der[k,s]+chDot-2om.D[sh,e])+div2[rho D[sh,e]]];
 (* d C = d_lambda(rho b) + d_A(rho (sh^A b + delta sh^A)). *)
 corner=at[D[rho b,lam]+div2[rho(sh b+D[sh,e])]];
 source=at[(2kap+th)D[rho,e]-rho spin2+2rho om.D[sh,e]];
 imp=at[D[2rho(kap+th),e]]; outward=Simplify[-raw+imp];
 checks=Simplify[{raw-mid,outward-corner-source,Det[gat]+at[vol]^2,
                   Norm[gat.iat-IdentityMatrix[4],Infinity],
                   Norm[at[hup]-iat.hat.iat,Infinity]}];
 <|"transverse"->z[[trans]],"point"->pt,"a rho w^r"->raw,"outward improved"->outward,
   "dC"->Simplify[corner],"J"->Simplify[source],"residuals"->checks|>
];
results={check[1,{0,0,0,0}],check[2,{0,0,0,0}],
         check[1,{0,1/3,1/4,0}],check[2,{1/3,0,1/4,0}]};
Scan[Print[InputForm[#]]&,results];
passed=And@@(SameQ[#["residuals"],ConstantArray[0,5]]&/@results);
Print["PASS = ",passed];
If[!TrueQ[passed],Exit[1]];
