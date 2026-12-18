checks = {
 "one-mode Husimi vacuum measure" -> (Integrate[Exp[-u], {u,0,Infinity}] === 1),
 "one-mode half-order vacuum amplitude" -> (Integrate[Exp[-u/2], {u,0,Infinity}] === 2),
 "phase-space Jacobian z=2 conjugate alpha" -> (Abs[Det[{{2,0},{0,-2}}]] === 4),
 "one-mode Wigner vacuum measure" -> (2 Integrate[Exp[-2u], {u,0,Infinity}] === 1),
 "trace-one/A-one defects" -> FullSimplify[(a^2-m)/a^2 == ((a^2-m)/m)/(1+(a^2-m)/m), a>0 && m>0],
 "trace-one separated-cat limit defect" -> FullSimplify[((1+s t)^2-(1+s t^2))/(1+s t^2) == (2s t+s(s-1)t^2)/(1+s t^2), s>=1 && t>0],
 "binomial displaced parity origin (n=0 through 12)" -> And@@Table[FullSimplify[Sum[Binomial[n,k] e^k(1-e)^(n-k)(-1)^k,{k,0,n}] == (1-2e)^n],{n,0,12}],
 "coherent satellite mean photon number" -> FullSimplify[Exp[-a^2] Sum[n a^(2n)/Factorial[n],{n,0,Infinity}] == a^2, a>0],
 "one-photon output trace" -> (Expand[1+e t^2+(1-e)t^2] === 1+t^2),
 "one-photon output Wigner completion" -> FullSimplify[1+2t Sqrt[e] x + t^2 (e (x^2+y^2-1)+(1-e)) == (1+t Sqrt[e] x)^2+t^2 e y^2+(1-2e)t^2, 0<e<1 && Element[{t,x,y},Reals]],
 "one-photon output Husimi completion" -> FullSimplify[1+2t Sqrt[e] x + t^2 (e(x^2+y^2)+(1-e)) == (1+t Sqrt[e] x)^2+t^2 e y^2+(1-e)t^2, 0<e<1 && Element[{t,x,y},Reals]],
 "purification tail exponent at maximizing dilation" -> FullSimplify[((1-l^2)/2-e(1-l)^2/(1-e) /. l->2e/(1+e)) == (1-e)/(2(1+e)), 0<e<1],
 "centered cutoff construction endpoints" -> (Limit[2^(2/c)/Beta[1/2,1-1/c],c->1,Direction->"FromAbove"]===0 && FullSimplify[Limit[2^(2/c)/Beta[1/2,1-1/c],c->2,Direction->"FromBelow"]==2/Pi])
};
Print[$Version];
Scan[Print[First[#], "  ", Last[#]]&,checks];
If[!And@@(Last /@ checks),Exit[1]];
