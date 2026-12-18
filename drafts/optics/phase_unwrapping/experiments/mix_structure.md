# 三波长混合截断族的临界行列式结构

归一化坐标 \(t,z_1,z_2\) 和截断参数 \(\lambda\) 均为无量纲实数。取
\[
 p(z)=\tfrac12\max(|z_1|,|z_2|,|z_1-z_2|),\qquad
 K_\lambda=\{(t,z): |t|\le1,\ p(z)\le1-\lambda |t|\},
 \quad 0\le\lambda\le\tfrac12.
\]
记 \(g(\lambda)=\Delta(K_\lambda)\) 为临界行列式。可容格允许非零格点落在边界上。已知 \(g(0)=3\) 和 \(g(1/2)=G_0=(901-61\sqrt{61})/216\)。纯校准端点证书见 [round2_global_proof.md](round2_global_proof.md)。

## 半代数性和可能的换支

对任意 \(\lambda\)，把 \(K_\lambda\) 表示为 14 条弱不等式。盖面用 \(\pm t\le1\)，侧面用 \(\pm 2\lambda t\pm\ell(z)\le2\)（两个符号独立，\(\ell=z_1,z_2,z_1-z_2\)）。在 \(\lambda=0\) 时只会出现重复约束。边界写成全部弱不等式成立且至少一条取等，内部写成全部严格成立。

用 Betke–Henk Lemma 2.2、2.3，将实矩阵 \(B\) 的合格条件 \(E(\lambda,B)\) 定义如下。要求 \(\det B\ne0\)，并满足以下两种条件之一。

- \(U_B^1\) 的三个基向量和三个循环差向量均在边界上。\(B(-1,1,1)^\top\)、\(B(1,-1,1)^\top\)、\(B(1,1,-1)^\top\) 均在内部之外。
- \(U_B^2\) 的三个基向量和三个两两和向量均在边界上。\(B(1,1,1)^\top\) 在内部之外，因而涵盖 \(U_B^3\) 的边界情形。

合格矩阵均生成可容格，且至少一个临界格可由合格矩阵表示。于是 \(g\) 的图像由以下实域一阶公式精确定义。
\[
 0\le\lambda\le\tfrac12,\quad d>0,\quad
 \exists B\,[E(\lambda,B)\wedge\det(B)^2=d^2],\quad
 \forall C\,[E(\lambda,C)\Rightarrow \det(C)^2\ge d^2].
\]
每个原子条件均由有理系数多项式表示。Tarski–Seidenberg 实域量词消去定理因此给出有理数域上的半代数图像。一个直接的后续论证是，在任意无量词表示式中，各非零多项式的乘积必须在整个图像上消失。否则在所有多项式均非零的一点附近，符号真值局部恒定，图像就会包含开集。取该乘积的无平方因子部分，剔除仅依赖 \(\lambda\) 的因子，再分离首项系数和关于 \(d\) 的判别式的零点。在其余参数开区间，各简单实根为代数解析函数。下文的连续性保证 \(g\) 在每个开区间跟随其中一支。分点有限且代数，足以排除无限交替或积聚式换支。实际最优分支数和所有分点的位置仍需判定。此论证没有消去全量词式，也没有计算其次数。［[Betke–Henk 原文，§2](https://arxiv.org/pdf/math/9909172)，[Bochnak–Coste–Roy，§1.4](https://link.springer.com/book/10.1007/978-3-662-03718-8)］

若给定按有理系数定义的代数候选 \(f\)，它与 \(g\) 的相等集合也由半代数条件定义。有限数值样点无法排除一个狭窄、甚至很靠近端点的严格低于 \(f\) 的参数区间。要认证 \(f\) 全域，需精确排除这些区间，或证明所有可能达到更低值的接触条件均不可行。

## 最优轴向与横向对角缩放

设 \(0\le\lambda\le\mu\le1/2\)。包含关系 \(K_\mu\subseteq K_\lambda\) 给出 \(g(\mu)\le g(\lambda)\)。对 \(D=\operatorname{diag}(s,r,r)\)，其中 \(s,r>0\)，有
\[
  D K_\lambda\subseteq K_\mu\quad\Longleftrightarrow\quad
  s\le1,\quad r\le1,\quad r(1-\lambda)\le1-\mu s.
\]
必要性来自中截面、盖面与轴向范围。充分性来自 \(r(1-\lambda u)\le1-\mu s u\) 在 \(u=|t|\in[0,1]\) 上为仿射不等式，两端同时成立即可。临界行列式满足 \(\Delta(DK)=|\det D|\Delta(K)\)，故每个这样的包含关系给出 \(s r^2 g(\lambda)\le g(\mu)\)。固定 \(s\) 时最优的 \(r\) 是 \(\min\{1,(1-\mu s)/(1-\lambda)\}\)。当 \(\mu>0\) 时，前一函数支在 \(s\le\lambda/\mu\) 上对应目标 \(s\)，后一支的目标导数是 \((1-\mu s)(1-3\mu s)/(1-\lambda)^2\)。相应的全域夹界为
\[
  C(\lambda,\mu)g(\lambda)\le g(\mu)\le g(\lambda),\qquad
  C(\lambda,\mu)=
  \begin{cases}
  \big[(1-\mu)/(1-\lambda)\big]^2 & \mu\le1/3,\\
  \lambda/\mu & \lambda\ge1/3,\\
  4\big/[27\mu(1-\lambda)^2] & \lambda\le1/3\le\mu.
  \end{cases}
\]
三种情形的最优 \(s\) 分别为 \(1\)、\(\lambda/\mu\)、\(1/(3\mu)\)。相交处两个公式一致。\(\mu=0\) 时取恒等变换。这里的最优性只针对保轴且各横向等比例的对角缩放。

这给出 \(g(\lambda)/(1-\lambda)^2\) 和 \(\lambda g(\lambda)\) 非减。可微处必满足
\[
 -\min\!\left\{\frac{2}{1-\lambda},\frac{1}{\lambda}\right\}g(\lambda)
 \le g'(\lambda)\le0 \qquad (0<\lambda<1/2).
\]
精确实域量词消去验证 \(1-C(\lambda,\mu)\le3(\mu-\lambda)\)。结合 \(g(\lambda)\le3\) 可取全域 Lipschitz 常数 \(9\)。连同半代数实函数的单调性定理，这还保证每一点的有限单侧导数存在，可对定点差商应用单调性定理。用已知两个端点代入得到点态夹界
\[
 \max\{3-3\lambda+\lambda^2,\ 3 C(0,\lambda),\ G_0\}
 \ \le g(\lambda)\le
 \min\{3,\ G_0/C(\lambda,1/2),\ F(\lambda)\}.
\]
式中的体积下界来自 \(\operatorname{vol}(K_\lambda)/8=3\int_0^1(1-\lambda u)^2\,du\)。\(F\) 是下一节已经验证可行的行列式。若仅需无需接触认证的初等上界，可独立用 \(3(1-\lambda/3)^2\)。对应格点写为
\[
 (j+(n+2m)/3,\ (1-\lambda/3)(2n+m,n+2m)),\qquad j,n,m\in\mathbb Z.
\]
在 \(0<p(2n+m,n+2m)<3/2\) 的第一壳层只有六个点，均有 \(p=1\) 且 \(n+2m\not\equiv0\pmod3\)，于是 \(|t|\ge1/3\)。更外壳层满足 \((1-\lambda/3)p>1\)。\(n=m=0\) 时非零点满足 \(|t|\ge1\)。取 \(\lambda=0\) 的构造和体积下界即证明 \(g(0)=3\)。

## 纯校准端点向内延拓

写 \(c=2\lambda\) 且 \(q(c)=(-12+5c+\sqrt{144-96c+13c^2})/(6c)\)（\(c=0\) 连续延拓）。已知 \(U^1\) 候选的行列式为
\[
 F(\lambda)=\frac{(6-2c+cq(c))(2-cq(c)+2cq(c)^2)}4.
\]
其可容性及严格局部最优性已有独立证书 [mix_branch_verify.wl](mix_branch_verify.wl) 和 [mix_branch_verify.txt](mix_branch_verify.txt)，因而 \(g\le F\)。由纯端点的等号轨道与此候选的六面证书，还可证明存在 \(\eta>0\)，使 \(g(\lambda)=F(\lambda)\) 对 \(1/2-\eta<\lambda\le1/2\) 成立。

若不存在这样的左邻域，可取 \(\lambda_j\uparrow1/2\) 使 \(g(\lambda_j)<F(\lambda_j)\)，并为每个 \(\lambda_j\) 选取一个满足 Minkowski 测试条件的临界基 \(B_j\)。其列向量都在共同的有界闭体 \(K_0\) 中。沿子列固定测试类型且 \(B_j\to B_\infty\)。行列式绝对值沿子列收敛到正数 \(G_0\)，故极限基非奇异。边界和内部之外的闭条件传到端点，因而 \(B_\infty\) 是端点测试集中一个达到等号的基。

端点证书在测试基的所有轨道中只允许 \(U^1\) 的一个等号轨道。用一组固定的体对称与保持 \(U^1\) 测试集的幺模换基，把 \(B_\infty\) 化为已知基 \(B_*\)，并把同一变换施到整条子列。体对称为固定的独立轴反射及横向六边形对称，适用于全部相邻 \(\lambda\)。每个 \(B_*\) 接触向量只有一个活跃面，其他面均有正间隙。充分靠近端点时，六个接触向量仍在边界且不会碰到任何其他面，因此落在候选分支的同一组六面上。六面行列式间隙证书对所有满足时间坐标范围的基都给出 \(|\det B_j|\ge F(\lambda_j)\)，与选择矛盾。此证明不要求已列尽端点一切临界格，所需的所有极限基均拥有闭测试条件。它也未给出 \(\eta\) 的可计算下界。［[端点等号轨道](round2_equality_notes.md)，[六面间隙和唯一活跃面](mix_branch_notes.md)］

## 单侧导数和全域凹性的排除

从显式根式，Mathematica 实际验证 \(F(0)=3\)、\(F(1/2)=G_0\)、\(F''>0\) 在整个开区间成立，并求得
\[
 F'_+(0)=-\frac{13}{6},\qquad F'_-(1/2)=\frac{-755+83\sqrt{61}}{54}.
\]
左端用体积下界和可行候选夹住，右端直接用上述延拓，得到
\[
 -3\le g'_+(0)\le-\frac{13}{6},\qquad
 g'_-(1/2)=\frac{-755+83\sqrt{61}}{54}.
\]
因此 \(g'_+(0)<g'_-(1/2)\)。更直接地，由 \(F\) 严格凸且与 \(g\) 两端取相同值，整个开区间上的 \(g\) 严格低于两已知端点的连线。所以真值 \(g\) 的全域凹性已排除。真值的全域凸性、左端精确导数及 \(g=F\) 的全域等式尚需独立全局证书。临界行列式和堆积密度 \(\operatorname{vol}(K_\lambda)/(8g(\lambda))\) 的曲率判据有别。

## 形变堆积的一手资料

- **同形且最早核读到的结构实验。** Van der Stam、Gantapara 等（2014）以及 Gantapara 学位论文第 5 章的 BF 确由 12 个梯面和两个六边盖组成。若固定一个数学上的相似截面模型，则盖面/赤道的线尺度比是 \(1-\lambda\)，本区间要求这个比在 \([1/2,1]\)。正文和附录给出了约 \(33\,\mathrm{nm}\) 的 BF 总长、总宽，以及图示。单凭总长、总宽无法确定盖面/赤道比值。文中另有一个去掉约 5% 轴向长度的轻微截尖样品，在理想同斜率模型下，按去除全轴向长度比例解读相当于 \(\lambda\approx0.95\)。模拟将浸没深度和极角固定，粒子仅可在液–气界面平移和转动。BF 的 \(0.50/0.52\) 是缩放后的面数密度共存值。［[Nano Letters 原文和附录，图 2C、3E、S4、S5](https://web.science.uu.nl/scm/Articles/2014/VanderStam_Nanolett_2014.pdf)，[乌得勒支学位论文第 5 章，第 59–67 页](https://web.science.uu.nl/scm/Theses/gantapara.pdf#page=65)］
- **同形且三维的数值堆积。** Lyu 等（2022）在研究五边金双锥超晶体时，还扫描了各底边边数的理想硬截尖双锥。其 \(n=6\) 结果报告约 \(0.87\)，并描述偶数底边粒子的单粒子晶胞。方法是在小周期胞做多次 Monte Carlo 加压，文章对形状被改变时的结果作了保留。正文未给可据以精确识别本 \(\lambda\) 的六边形帽面比值或相应解析基。［[Advanced Materials 原文，图 2 和相邻正文](https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/adma.202200883)］
- **异形的解析分区参照。** Chen、Klotsa、Engel、Damasceno 和 Glotzer（2014）研究三类三角群对称的双参数多面体。先以小晶胞模拟生成候选，随后用接触方程构造局部最优的布局，并按密度分支及求导情况划分平滑边界、切触边界和脊。对中心对称子族采用格堆积。文章第 IV.B 节讨论了漏掉窄参数区域的可能性，并以细采样和相邻区匹配缓解。Haji-Akbari 等（2013）对全顶点截断的三角双锥报告八个小晶胞密堆积结构，六个为两粒子胞，两个为四粒子胞。其中有一处二阶导数变而一阶导数连续。这两篇为形变中出现不同类型换支提供实证。［[Chen 等原文，§IV–V](https://arxiv.org/pdf/1309.2662)，[Haji-Akbari 等原文，§II、IV](https://arxiv.org/pdf/1304.3147)］
- **固定形状的精确方法。** Betke–Henk 的定理和 Algorithm 4.2 用于任意固定三维中心对称多面体的格堆积。其接触枚举、局部驻点、格可容性步骤可移植到参数多面体。本族仍需加入参数可行区、退化或多重接触、候选相交的精确比较，才能给出何处换支。［[Betke–Henk 原文，§2–4](https://arxiv.org/pdf/math/9909172)］

检索用语包括 `hexagonal bifrustum densest lattice packing critical determinant`、`hexagonal truncated bipyramid packing solid truncation`、`Gantapara hexagonal bifrustum`、`Complexity in Surfaces of Densest Packings`。上述资料证明了同形实验、同形三维数值堆积和相邻形变方法的存在。本次核读未发现它们给出与 \(0\le\lambda\le1/2\) 同参数的解析全域临界行列式，文献覆盖的限度见各条。

## 复现

在项目根目录运行以下命令。脚本用 `Resolve` 核验缩放包含、三段最优值及其取到、全域 Lipschitz 比较，用 `Reduce` 核对初等上界的整数壳层，并从根式精确核验候选的两端、严格凸性和必要斜率范围。本次实际退出码为 0，全部布尔检查为 `True`。［[脚本](mix_structure.wl)，[实际输出](mix_structure.out.txt)］

```powershell
& 'C:/Program Files/Wolfram Research/WolframScript/wolframscript.exe' -file 'experiments/mix_structure.wl'
```
