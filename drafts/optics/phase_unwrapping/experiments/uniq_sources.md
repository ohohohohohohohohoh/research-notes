# 由三维测试格唯一性推出全部临界格唯一性

**可用的依据是 Minkowski 1904 年原刊的连续变形论证。** 对固定的三维中心对称凸体，从任一临界格出发，可以沿可容且共体积恒定的路径到达一个带 Minkowski 测试集的临界格。若测试集的等号格只有一个凸体对称轨道，并且该轨道相对于全部可容格严格局部最优，则它是全部临界格的唯一轨道。这里只要求每条路径到达某个测试格，不要求不同测试格所在的临界格空间彼此连通。

## 1904 年原刊逐页核对

H. Minkowski, *Dichteste gitterförmige Lagerung kongruenter Körper*, Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, mathematisch-physikalische Klasse (1904), 311–355。实际读取哥廷根大学图书馆原刊扫描。PDF 第 2 页开始对应原刊第 311 页。Minkowski 的待堆积体为 \(K\)，差体记作 \(\mathfrak K=K+(-K)\)，格的共体积记为 \(\Delta\)。用任意给定中心对称禁入体 \(C\) 时，可直接令 \(K=C/2\)，于是 \(\mathfrak K=C\)。可容条件允许非零格点位于边界。［[原刊扫描](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf)，[§1，Nr. 3–5](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf#page=4)］

| 位置 | 涉及起始格和路径的原文内容 |
| --- | --- |
| §3，Nr. 8–9，pp. 317–318 | 从给定的可容格考虑九个基系数的连续变化。若边界格点不张成三维，固定包含其张成空间的格平面，再压缩第三方向即可严格降低共体积直到新接触。因此任一临界格已具有三个独立边界接触。在该格本身的接触中取体积最小的独立三元组。其对称八面体除原点及六顶点外无其他格点。 |
| §4，Nr. 10–11，pp. 318–320 | 这种无额外格点的八面体只有两种。三个接触向量生成原格，或生成指数二子格，原格添入三向量和的一半的陪集。更换坐标只改写格的表示。 |
| §5，Nr. 13–15，pp. 321–324 | 起始三接触在边界且维持其三条等式时，第一类八面体的有限条件是式 (11)–(13)。第二类可用八个半整数向量的式 (14)。这些弱不等式保证整体可容，而不只是检查新接触。 |
| §6，Nr. 16，p. 324 | 先明确规定连续改变基系数，同时维持上述有限条件，令共体积不增。关键原文是“kontinuirlich derart zu variiren, daß \(\Delta\) sich verringert oder wenigstens nicht zunimmt”。 |
| §6，Nr. 17–19，pp. 324–328 | 从第一类八面体出发，以固定接触、沿指定向量的平行投影等操作推进到新的边界格点。投影边界在目标方向平坦时，先沿相应线段走到端点，共体积保持不变。第 18 条解释六接触后哪些额外条件仍须检查。第 19 条补上提前出现三向量带符号和的情况。期间出现第二类八面体时，后续用下一条的变形。 |
| §6，Nr. 20–21，pp. 328–329 | 第二类在保持可容条件的同时继续作不增共体积的变形，得到三对新的半整数边界接触。随后把指数二表示改写为整数基。余下一对半整数接触是否也在边界，给出测试 II 或 III。第 21 条把以上终态整理为现代常用的 I、II、III 三组。 |

［[§3，起始格和极小八面体](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf#page=8)，[§5，有限可容检查](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf#page=12)，[§6，连续变形](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf#page=15)，[终态分类](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf#page=20)］

几点用于复核初始和终止条件。

- 证明极小八面体无额外格点时，任何额外格点都必须已在 \(\partial C\)。将它写成三顶点向量的实线性组合，系数绝对值之和不超过 \(1\)。由于它不是任一顶点，每个非零系数的绝对值都严格小于 \(1\)。用该点换下对应顶点对，仍为独立三元组且八面体体积严格下降。
- 第 17 条的“先不出现第二类”用来区分分支。已有或首先到达第二类八面体时，以同一格切换至第 20 条。把一个整数坐标表示换成另一个，或从指数二子格与陪集的表示换回整格基，在格空间中都没有跳跃。
- 第 21 条的测试 I 为三基向量和三循环差接触，额外的三个带符号和在差体之外。测试 II 为三基向量和三个两两和接触，总和在差体之外。测试 III 加入总和接触。因而这些终态均包含在目前证书使用的闭测试条件中。
- Mathematica 实际核对了 Nr. 8 的单向压缩行列式、Nr. 9 的单列替换恒等式，以及 Nr. 19、20 的两次坐标变换和终态测试集。程序只核对代数转写，连续变形沿用原刊论证。［[脚本](uniq_sources.wl)，[运行输出](uniq_sources.out.txt)］

## 量词与唯一性推论

把 \(C\)-可容格空间赋予 \(\mathrm{GL}_3(\mathbb R)/\mathrm{GL}_3(\mathbb Z)\) 的商拓扑。由 §3、§4，从任一指定的临界格 \(L_0\) 可进入 §6 的初态。§6 的有限步连续变形在固定 \(C\) 下保持可容，且把格的共体积最多降到其起始值。起始值已经是 \(\Delta(C)\)，所以路径上各格共体积均为 \(\Delta(C)\)。终点具有上述测试集。这一量词来自复读原刊的构造性证明。Betke–Henk 所陈述的 Lemma 2.2 和 Theorem 2.1 的量词是**存在**一组临界测试格，单独援引这两条无法建立任一起始格的等共体积路径。其 §4 对已有临界测试格的特定仿射退化也给出一个保持共体积移动到新接触的例子。［[Minkowski 原刊 §3–6](https://gdz.sub.uni-goettingen.de/download/pdf/PPN252457811_1904/LOG_0038.pdf#page=8)，[Betke–Henk，§2、§4](https://arxiv.org/pdf/math/9909172)］

设等号测试基全部属于一个凸体对称轨道。若其中某基在全维实基空间中具有严格局部最小，商映射的开映射性质使它所生成的格在临界格空间中成为孤立点。任一严格局部最优格的凸体对称像也严格局部最优。由于临界格空间为 Hausdorff，终点这一孤立点既开又闭。连续路径的像连通，并且含终点，故整条路径取同一格。起始格于是属于该轨道。由此，从单一等号轨道和全维严格局部最优推出全局唯一，唯一性按凸体线性对称理解。

在当前混合双棱台中，严格局部最优依赖正的参数 \(\lambda\)。六个接触向量各只有一个活跃面，六个外移松弛偏导为正，且固定六接触的切向行列式有严格间隙。这三项构成全维证书。纯校准端点已有单一等号测试轨道，故该端点满足全局唯一性推论。在其他 \(\lambda>0\) 处，同一推论适用于已完成等号轨道核对的参数。\(\lambda=0\) 的六面行列式在仿射空间退化为非孤立，不能套用严格性。［[纯校准端点等号证书](round2_equality_notes.md)，[正混合参数的全维严格性](mix_branch_notes.md)］

## 后续文献中的可用结论和范围

- **Swinnerton-Dyer（1953）及 Cassels。** Swinnerton-Dyer 以充分小的邻域内没有较低行列式定义 extremal，包含非严格局部极小，且任一临界格都是 extremal。Cassels 第 V 章 §8, Thm. VIII 重述并复现其论证，对任一有界、开、原点对称凸体的临界格，接触至少 \(n(n+1)/2\) 对。§9.2 说明此结论延伸到极值格。这是接触数下界。§8.5, Thm. XII 则另述三维临界值只须考察三种测试条件，证明指回 1904 年原文。Cambridge 原文页实际核到定义与书目信息，证明用 Cassels 正文交叉核对。［[Swinnerton-Dyer，pp. 161–162](https://doi.org/10.1017/S0305004100028188)，[Cassels，pp. 155–157、162、165](https://unina2.on-line.it/sebina/repository/catalogazione/documenti/Cassels%20-%20An%20introduction%20to%20the%20geometry%20of%20numbers.pdf)，[Springer 书目](https://link.springer.com/book/10.1007/978-3-642-62035-5)］
- **Voronoi 与 Gruber。** Voronoi 原刊 Nr. 17 在正定二次型空间刻画局部极值，充要条件是完美且伴随型落在相应域的内部，即通常所称的 perfect + eutactic。其球格堆积解释涉及欧氏范数。Schürmann 的 perfect 且 strongly eutactic 条件涉及局部周期球堆积。Gruber 延伸至光滑、严格凸体，分别处理 semi-stationarity 和 ultra-maximum，并有 Baire 意义下泛型凸体的全局唯一性结果。特定的非光滑双棱台需要独立证明，泛型结论未指定该参数族。现有的多面体严格局部证书不依赖光滑性。［[Voronoi 1908 原刊扫描，Nr. 17，pp. 126–130](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0133/LOG_0010.pdf#page=31)，[Schürmann 正文](https://arxiv.org/abs/0808.2013)，[Gruber 2014](https://link.springer.com/article/10.1007/s10231-012-0308-4)，[Gruber 2011 自述综述，§2、§3](https://www.mathnet.ru/links/53fdceea668247cafb204e0009065bb2/tm3347.pdf)］
- **Dostert–Vallentin 与 Miller。** Dostert–Vallentin §2 和 Miller §3.2.6, Thm. 3.2.11 以“给定局部临界格”引出 Minkowski 测试形态，措辞看起来强于 Betke–Henk 的存在式陈述。此处采用可在 Minkowski 扫描中逐步核对的等共体积路径，不额外声称原格未经形变就必有测试基。Miller §3.2.5, Prop. 3.2.10 另给出多面体局部临界的支持法向锥条件，以及唯一活跃支持面且正系数时的切向判据。该判据本身局限于邻域。［[Dostert–Vallentin，§2](https://arxiv.org/pdf/1806.10878)，[Miller，§3.2.5–3.2.6](https://aaltodoc.aalto.fi/bitstreams/a3604d04-c6d6-409e-ba81-be4983efcd67/download)］

检索使用 `Minkowski Dichteste gitterförmige Lagerung kongruenter Körper 1904 Göttingen`、`Swinnerton-Dyer Extremal lattices of convex bodies`、`critical lattice continuous deformation Minkowski`、`uniqueness lattice packings extreme density Gruber`、`Voronoi perfect eutactic convex polytope`，并沿 Betke–Henk 的 [Min04]、Cassels 第 V 章和 Gruber 的原文引用回查。1904 年扫描用 Poppler 实际渲染 pp. 312–329 逐页核读。公开档案中所查到的针对本量词的直接依据来自 1904 年原文的分步构造。
