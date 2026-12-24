# A usable uniform exponential moment for every F19 optimizer

Private mathematical working note, 2026-12-23. The sharp constant 1 remains open. This note improves a previously enormous effective prefactor, not the global Wigner-to-Husimi ratio.

## Statement and assumptions
Use the physical phase-space r=(x,p), dmu=dr/(2 pi); H(f)=(1/2) int |<r|f>| dmu; W_vac=exp(-|r|^2)/pi. Put J(f)=||W_f||_1 and S=sup J/H^2. For an attained maximizing f, scale to H(f)=1 and displace to center the probability dnu=|<r|f>|dmu/2. Then
    E_nu exp(|r|/200) < 25 .
This uses (i) the global Euler equation (the Wigner function's zero set has zero area, supplied by the previously proved qualitative regularity); (ii) the separately proved centered optimizer variance V=E_nu|r|^2<2104 in EXACT_GAUSSIAN_MARKER_NODAL_THRESHOLD.md, and (iii) the real-phase, second-derivative estimate proved there. The qualitative exponential-tail argument did not use this new effective prefactor, so there is no loop.

## A quantitative real-cross bound for the outer slice
Define
    t(R)=nu{|z|>R}, B(R)=E_nu exp[-(|z|-R)^2/4],
    v_R=int_{|z|>R} <z|f> |z> dmu(z).
The coherent kernel modulus exp(-|z-w|^2/4) and reconstruction imply
    (1/2) int |<w|v_R>-1_{|w|>R}<w|f>| dmu(w) <= 2 B(R).
Indeed on each side only the cross-border coherent part remains; the integral of the modulus over labels at distance >=d is 2 exp(-d^2/4) in dmu. Hence |H(v_R)-t|<=2B and, with ell_f(g)=(1/2)int (<w|f>/|<w|f>|)^* <w|g> dmu, |ell_f(v_R)-t|<=2B. If H(v_R)<t/2, then t<=4B. Otherwise, for t>0 put g=v_R/H(v_R), H(g)=1. The physical probability dnu_g=|<r|g>|dmu/2 has
    nu_g{|r|<R-h} <= 4 exp(-h^2/4).
This follows by absolute integration of the synthesized tail and H(v_R)>=t/2. All estimates apply without nodal regularity of g.

Set q=99/100, m=2/(1+q), v=4q^2/(1-q^2); use the trace-one Gaussian filters L_y of the Gaussian marker note. For f,g, write p_y=H(L_y f), p'_v=H(L_v g). Their product, normalized by m^2, gives independent centers Y,Y'. Their difference K has distribution U-U'+X with U,U' independent of respective laws nu,nu_g, and independent centered X~N(0,vI_2). If R>=920, then
    Pr{|K|<400} <= 2104/450^2 + 4 exp(-49/4)+exp[-3600/(2v)] < .0106 .
Indeed on |U|<=450, |U'|>=R-7 and |X|<=60 one has |K|>=403. The Gaussian radial tail in two dimensions is exact.

Reconstruct f,g from L_y f,L_v g. Undoing their centers turns the cross Wigner into e^{ik.e.r}G, k=|K|, times an immaterial global phase, midpoint translate, and G=W(D(-y)L_y f,D(-v)L_v g). For k<400, use ||G||_1<=sqrt(2)p_y p'_v. For k>=400 use the real-phase inequality from the Gaussian marker note,
    ||Re(e^{ik.e.r}G)||_1 <= (2/pi)||G||_1 + C k^{-2}||partial_e^2 G||_1, C<.770.
At this point one does NOT use its marker weight k^2-2c. The needed estimate for the bare cross norm is
    int int ||partial_e^2 G||_1 dmu(y)dmu(v) <= 4m^2 [4+8/(1-q^2)]
even with e depending measurably on y,v. Indeed the coherent synthesis masses normalized by 2m induce independent labels r,r'~N(0,2I/(1-q^2)). The cross-coherent Gaussian's directional second derivative has L1 norm <=4+|r-r'|^2. The preceding identity follows directly by Tonelli, without any independence between e and the labels. The Hilbert and modulation-space Bochner integrals converge by the same absolute bounds.

Writing a=2sqrt(2)/pi, we conclude
    ||Re W(f,g)||_1 <= a m^2 + (sqrt(2)-a)m^2 Pr(k<400)
                            + (4 C m^2/400^2)[4+8/(1-q^2)]
                     < .925 .
The last inequality follows from m^2<1.011, .9<a<.901 and sqrt(2)<1.415.

## Euler inequality and finite Laplace integration
At an attained maximizing f in this normalization,
    Re int sign(W_f) W(f,v_R) dr = S Re ell_f(v_R).
Thus in the nontrivial normalized-tail case, S(t-2B)<=.925(t+2B). With S>=1 this gives t<=2(1+.925)/(1-.925) B<52B. Together with the small H(v_R) case this holds for all R>=920, and trivially when t=0.

Set a0=1/200, R0=920 and M any finite truncation radius. Integrate t(R)<=52B(R)+1_{R<R0}t(R) against a0 exp(a0 R) over 0<=R<=M. With Z=|r|, exp(a0 R)<=exp(a0 min(Z,M)) exp(a0|R-Z|). Tonelli gives
    (1-52 a0 K) E exp(a0 min(Z,M)) <= 1+a0 int_0^R0 exp(a0 R)t(R)dR,
    K=int_R exp(a0|x|-x^2/4)dx=2sqrt(pi) exp(a0^2)(1+erf(a0))<3.566.
On the early interval use convexity exp(a0 R)<=1+(exp(4.6)-1)R/920. Since int t<=sqrt(V) and int Rt=V/2,
    RHS <= 1+.005[sqrt(2104)+(exp(4.6)-1)1052/920] < 1.8 .
Finally 1-52*.005*3.566>.072, so RHS divided by its coefficient is strictly less than 25. Let M increase to infinity. In particular all centered Husimi-amplitude moments are explicitly bounded by 25*200^j*j! for every positive integer j. This does not by itself provide a practically small fixed Fock cutoff, nor imply the nodal bound N<=D.
