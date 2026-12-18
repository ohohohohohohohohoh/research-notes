# G1–G4 的几何与光学先行文献

本文保留首次针对构造界的文献核查；随后 G5 已将构造值提升为该固定截断比的全局临界行列式。该进展不改变对不同形状参数、取向或多粒子原胞的文献比较限制。[G5 全局证明](round2_global_proof.md)

本核查以 [极限几何](limit_geometry.md) 的 $K_{\alpha,\lambda}=\{(u,z): |u|\le1,\ z\in(1-\lambda|u|)P_\alpha\}$ 为对象。$\alpha$ 是波数比，$\lambda\in[0,1/2]$ 是归一化校准坡度。任意范数的临界格动力学、等分布和体积等号的铺砌判据都有成熟先例。截头六角双锥及其数值堆积也已有同形族先例。此次检索尚未确认本光学模型的最坏情形极限方程、维数分界、三频极限波数或纯校准几何体的精确临界值已被发表。

## G1　任意范数的 Dirichlet 理论

| 原始结果 | 与 G1 的重合及适用条件 |
|---|---|
| Kleinbock–Rao，《A Zero-One Law for Uniform Diophantine Approximation in Euclidean Norm》，§2 Proposition 2.1 | 对任意整体范数及非增连续 $\psi$，将逼近归约为对角流避开由临界行列式归一的目标。该文具体的零一律另有欧氏等条件。固定 $\alpha,\lambda$ 后，$K_{\alpha,\lambda}$ 正是一个整体范数的单位球，已有此抽象框架。[原文](https://academic.oup.com/imrn/article/2022/8/5617/5921121) |
| Kleinbock–Rao，《Weighted Uniform Diophantine Approximation of Systems of Linear Forms》，Propositions 2.1–2.2、Theorem 2.3 | 权重对角流、整体范数及临界轨道避让已统一处理。Theorem 2.3 对任意有正 Lebesgue 测度的有界参数集给等分布，可以替代 G1 中的定性存在性步骤。Theorem 1.5(b) 的精确 Dirichlet 结论使用乘积型范数，其证明里的临界格结构依赖截面恒定。[原文](https://arxiv.org/pdf/2111.07115) |
| Kleinbock–Rao，《Abundance of Dirichlet-improvable Pairs with Respect to Arbitrary Norms》，Theorem 3.1、Remark 5.3 | 对三维等截面柱给临界格结构。Remark 5.3 明确提出非柱型 $\mathbb R^3$ 范数的类似研究。[原文](https://arxiv.org/pdf/2107.10298) |
| Agin–Weiss，《The Dirichlet Spectrum》，2024 年预印本，Theorem 2、Corollary 3 | 总维数至少 3 时，指定任意整体范数与正权重的图格最短向量 $\limsup$ 谱为整区间，每个开集有不可数多个实现给定谱值的参数。固定一个 G1 范数可沿用此抽象结论。其量词是固定范数和固定设计的单轨道 $\limsup$。G1 可在每个预算重选波数，且波数比本身也进入范数。[原文](https://arxiv.org/pdf/2412.05858) |

G1 具光学模型特异性的步骤是从连续光程、闭盒碰撞、$2h$ 排除窗及随光程增长的校准误差，归约出实际禁体，并证明其一致收敛到 $K_{\alpha,\lambda}$。Kleinbock–Margulis Theorem 1.3 另给光滑紧支撑试验函数指数型等分布误差。要把它变成光学首项的误差率，还须控制趋近阈值时缩小的比值开集、格邻域及试验函数常数。[Marklof–Strömbergsson §5.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n3-p12-p.pdf)，[Kleinbock–Margulis Theorem 1.3](https://people.brandeis.edu/~kleinboc/Pub/lang3.pdf)

## G2–G3　已知临界格与模型的维数分界

- 三维等截面柱的底部归约已有 Mahler 1946 的圆柱特例，以及 Chalk–Rogers 和 Yeh 1948 的凸平面底推广。Kleinbock–Rao 式 (3.2) 对柱高 $2$、底部为中心对称凸平面域给出柱体临界行列式等于底部临界行列式，Theorem 3.1 对非平行四边形底另给三维临界格结构。Chalk–Rogers 1949 有勘误。四维三维球底的等截面特例有 Woods 1958。Kleinbock–Rao 的 Remark 5.2 对任意高维底未承诺该等式。G2 的全维等截面结果借用的是特殊横截面可铺砌与显式构造。[Mahler 1946](https://carmamaths.org/resources/mahler/docs/086.pdf)，[Chalk–Rogers 1948](https://doi.org/10.1112/jlms/s1-23.3.178)，[1949 勘误](https://doi.org/10.1112/jlms/s1-24.3.240-s)，[Yeh 1948](https://doi.org/10.1112/jlms/s1-23.3.188)，[Woods 1958](https://doi.org/10.1112/jlms/s1-33.3.357)
- 二维 $K_{\alpha,\lambda}$ 是中心对称六边形，$\lambda=0$ 时退化为四边形。它的体积界可达属于古典平面铺砌与最小行列式理论。G2 进一步将该事实转化为具体误差模型的混合首项，其中包括 $3/2$ 的校准系数。[Mahler 1947 平面最小行列式原文](https://carmamaths.org/resources/mahler/docs/098.pdf)
- G3 使用 Mahler 的临界格存在性，以及 McMullen 的平移铺砌必要条件。等号使半体的临界格堆积达到密度 1。正坡度至少三维时出现非中心对称棱台侧面，因而把经典必要条件与光学首项损失联系起来。面必须中心对称的判据和非铺砌蕴含严格格堆积损失均已有一般理论。[Mahler 1946](https://carmamaths.org/resources/mahler/docs/090.pdf)，[McMullen 1980](https://doi.org/10.1112/S0025579300010007)

## G4　三维六角截头双锥及已有数值

$P_{(1,1)}$ 的六个顶点为 $(2,0),(2,2),(0,2),(-2,0),(-2,-2),(0,-2)$。横向线性变换矩阵为 $\bigl(\begin{smallmatrix}1/2&-1/4\\0&\sqrt3/4\end{smallmatrix}\bigr)$，变换后是单位正六边形。两顶端截面的线尺度是中央截面的 $1-\lambda$。G4 在几何上属于 **hexagonal bifrustum / truncated hexagonal bipyramid**，$\lambda=1/2$ 的上下端边长恰为中央的二分之一。若 $H$ 是从中央到未截尖顶的高度，$h_{\mathrm{cut}}$ 是从中央到截平面的高度，同一情形也可写为 $h_{\mathrm{cut}}/H=1/2$。在此比值相同的情况下，整体高宽比的变化可以用轴向线性拉伸吸收。

- Van der Stam 等 2014 年 *Nano Letters* 明确研究 hexagonal bifrustum，在液气界面得到了二维自组装超晶格。接触规则包含取向及界面能，目标与 G4 的三维平移格堆积有实质差别。[论文、图 1 与图 3](https://web.science.uu.nl/scm/Articles/2014/VanderStam_Nanolett_2014.pdf)
- **最直接的三维数值前例**是 Lyu 等 2022 年 *Advanced Materials* 图 2。文章模拟正 $n$ 边形截头双锥，对每个形状约做 300 次压缩，每个初始可变胞含 2 至 6 个粒子。$n=6$ 得到一个反复出现的高密结构，报告密度约 **0.87**。正文明确偶数 $n$ 的这些结构有一粒子原胞，因此 $n=6$ 给的是同形族的三维格堆积候选。正文只说形状的截头和各向异性参数接近实验值，未列 $n=6$ 的端面/中央边长比或精确格基。期刊补充文件 URL 返回 HTTP 403，HAL 记录仅列原稿且对应 PDF 访问受限。现有文字不足以核实是否为 $1/2$ 截断比；该数值也不构成全体格的最优证明。[期刊正文与图 2](https://doi.org/10.1002/adma.202200883)，[HAL 记录](https://hal.science/hal-03648507)
- Whitworth 1951 精确求过圆形底、两尖顶保留的双圆锥。Nowak 2017 引用其值 $\Delta=\sqrt6/8$，适用于 $\sqrt{z_1^2+z_2^2}+|u|\le1$ 的归一化。截立方体、截球是不同体族。Haji-Akbari 等 2013 的三角双锥变形截去全部五顶点，且使用多粒子周期布局。这些值均不能转用到 G4。[Whitworth 1951](https://doi.org/10.1112/plms/s2-53.6.422)，[Nowak 2017 式 (6)](https://cm.episciences.org/9470/pdf)，[Haji-Akbari 等 §II.A](https://arxiv.org/pdf/1304.3147)
- **给定三维体的精确算法已经存在。** Betke–Henk 2000 算法 4.2 接受任意给定三维凸多面体的顶点或支撑面，依据 Minkowski 格接触分类比较有限组配置。对 G4 输入半体即可按最密格堆积求 $\Delta(K)$。该固定截断比有有理半空间表示；原文 §5 的表格只列正多面体和阿基米德多面体，未列这一族。三维算法不自动提供更高维的对应值。[Betke–Henk 2000，算法 4.2、Theorem 5.1](https://arxiv.org/pdf/math/9909172)

在 G4 的归一化下，$\operatorname{vol}K=14$。行列式 $25/12$ 对应构造密度 $21/25=0.84$。本研究后续受限格族行列式 $(901-61\sqrt{61})/216$ 约为 $1.96562393411895$，相应构造密度约 $0.890302549548674$。这些是具体构造的密度，和 Lyu 的 $0.87$ 缺少经过核实的同参数基础。用英文形状别名和 $1.9656239341$、$0.8903$、$\sqrt{61}$ 搜索，未发现三维同参数精确常数的匹配原始来源。这项检索不能排除不同坐标或表示下已经计算过该数。

形状与密度计算已实际运行 Wolfram Language 15.0.1。给定上述矩阵及按顺序排列的六顶点，执行 **FullSimplify[(#.# &) /@ transformed]** 并对相邻顶点差作相同内积检查，两者均得到六个 1。执行 **Area[Polygon[vertices]]** 和 **2 area Integrate[(1-u/2)^2,{u,0,1}]** 分别得到 12、14。再用 **N[{det,(7/4)/det},14]** 验证受限格族提供的数值。行列式的全局最小性未由这一计算验证。

## 光学引用链

- de Groot 1994 已用光学相位确定合成条纹阶数，突破合成波长的量程解释。Falaggis、Towers、Towers 的 excess fractions 系列已给波长选择、相位噪声、波长不确定性与量程的定量联系。2014 年全文 §3–5 包含波长和折射率不确定性的传播、相关性、特定条纹计算式的统计可靠性。图 1 和式 (14) 用离散余量判据，与连续位置上的最坏可辨识性属于不同结论。[de Groot 1994](https://doi.org/10.1364/AO.33.005948)，[Falaggis 等 2012](https://pubmed.ncbi.nlm.nih.gov/23033015/)，[2014 作者全文](https://wrap.warwick.ac.uk/id/eprint/97977/7/WRAP-algebraic-solution-multi-wavelength-interferometry-Towers-2014.pdf)
- Guo 等 2020 图解双波长误差容限与量程，表 1 列指定 EF 等方法下的最大绝对误差。Zaidi 的 Berkeley 论文第 4 章式 (4.35)–(4.36) 在近波长条件下用三倍标准差准则得到双波长量程与相位标准差互为倒数的上界。G2 因此应突出最坏确定性判据下的尖锐常数与联合校准公式。[Guo 等 2020](https://opg.optica.org/ao/abstract.cfm?uri=ao-59-29-9272)，[Zaidi 第 4 章](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2021/Archive/EECS-2021-222.pdf)
- Akhlaq 等已经在测距和波长选择中用投影格、最邻近格点和方差权衡。频率梳实证同样联合处理相位与波长不确定性，按扩展不确定度选四波长。两条引用链限制“首次用格”和“首次在不确定性下选波长”的主张。[Akhlaq 等格基](https://arxiv.org/abs/1508.04126)，[Akhlaq 等选波长](https://arxiv.org/abs/1602.01906)，[频率梳测距 §2.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12116227/)

可确证的研究内容是借用已有临界格与等分布方法，证明这一确定性光学模型的近零噪声极限、正校准项的严格量程损失，以及三波长外层频带优化和内层临界值的上下界。此次原始文献核查覆盖了精确格堆积、纳米晶数值研究、整体范数的 Dirichlet 理论和光学误差设计。现有记录不能确立研究优先权。
