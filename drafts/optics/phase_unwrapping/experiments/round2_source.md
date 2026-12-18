# 三维格堆积源码核查与多重接触处理

## Fruitcase 的运行与证据等级

通过 GitHub 公开仓库检索找到 `soberg/fruitcase`。以 `git clone --depth 1 https://github.com/soberg/fruitcase.git <临时目录>` 取得提交 `951fe2b12d257f048d6bd4ef10fe989eaf73a0cd`。`src/densest_lattice_packing.cpp` 的主循环列出 I–IV，布局符合 Betke–Henk 的面分配与行列式极值搜索。第 IV 类通过数值求解法线系数、求新法线的支撑值并替换对应接触方程。源码有具体的运算限制。法线线性系统按浮点阈值判秩，`rank == 2` 直接返回，处理该情形的旧块被注释。候选极值、线性可行性及可容许性流程亦使用 `double` 和 `eps`，初值为 `1e-7`，并有报告中止案例的 `--errortofile` 选项。现有源码可作数值候选的独立来源。全局证书仍须以覆盖完整的精确算术给出，包括对被跳过情形的证明。 [仓库固定版本](https://github.com/soberg/fruitcase/tree/951fe2b12d257f048d6bd4ef10fe989eaf73a0cd) · [IV 替代支撑处理](https://github.com/soberg/fruitcase/blob/951fe2b12d257f048d6bd4ef10fe989eaf73a0cd/src/densest_lattice_packing.cpp#L305-L479) · [I–IV 主循环](https://github.com/soberg/fruitcase/blob/951fe2b12d257f048d6bd4ef10fe989eaf73a0cd/src/densest_lattice_packing.cpp#L1499) · [命令行与 eps](https://github.com/soberg/fruitcase/blob/951fe2b12d257f048d6bd4ef10fe989eaf73a0cd/src/main.cpp#L63-L102)

实际在 Ubuntu 24.04 WSL 对临时克隆执行 `make -j2 densest_lattice_packings`，首个致命错误为 `polymake/Main.h: No such file or directory`。再以 `apt-get download` 下载发行版的 `libpolymake-dev`、`libpolymake-dev-common`、`libpari-dev`、`libflint-dev`、`libgmp-dev` 和 `libmpfr-dev`，用 `dpkg-deb -x` 解包到临时目录。将其 `usr/include`、`usr/include/x86_64-linux-gnu` 和 `usr/include/polymake/external` 加入 `g++ -std=c++20 -fsyntax-only` 后，编译到 `polytope.h:24`，因 polymake 4.11 的开发包缺少旧 `polymake/graph/HasseDiagram.h` 停止。Ubuntu 22.04 WSL 也未预装 polymake 或 PARI。原始 Makefile 硬编码了 PARI 2.7.4 的 Darwin 目录，polymake 编译配置被注释。当前未生成可执行程序或该凸体的 Fruitcase 数值结果。 [固定版本的 Makefile](https://github.com/soberg/fruitcase/blob/951fe2b12d257f048d6bd4ef10fe989eaf73a0cd/src/Makefile) · [旧头文件依赖](https://github.com/soberg/fruitcase/blob/951fe2b12d257f048d6bd4ef10fe989eaf73a0cd/src/polytope.h#L16-L25)

## 何时应在额外的支撑方程上取驻点

Betke–Henk 的 Theorem 2.1 在一个临界格代表上，对每个接触向量任意选择一个通过它的支撑平面。I、II、III 直接在这些等式给出的仿射空间上有行列式绝对值的局部极小。IV 的保证清楚地要求替换第六个支撑平面。§4 定理 4.1 后的备注再次明确这一替换。§3 的闭面可行性只筛接触向量是否在对应面内，其目的与驻点判定有别。算法 4.2 中 R0 是闭面可行性，R1–R2 是包含全部所需局部极小值的仿射驻值搜索，R3 还需用 Lemma 2.3 确认真实格可容许。§5 的备注说明作者使用数值实现找候选面，再对选定面调用 Maple V。 [Betke–Henk 原文，§§2–5](https://arxiv.org/pdf/math/9909172)

设第六接触向量 $u_6$ 位于最小面的相对内部。任何通过它的支撑平面都包含此最小面的仿射包。事实上，对面上任一点，可在面内延续由该点至 $u_6$ 的线段。支撑线性函数在这条线段内部达到其上界，因而在整条线段上取相同值。模型中使用**第六触点最小面的仿射包**代替单个第六支撑方程，仍保留另外六个选定的支撑方程。所得仿射空间包含当前基矩阵，并同时包含于使用原第六支撑平面和替代支撑平面的两个仿射空间。对其中正确空间的局部极小也在这个更小的空间上成立。这适用于同为七触点的 III 和 IV。若第六触点在某个面的相对内部，最小面就是该二维面，其支撑平面唯一。此时单面方程已经足够。若它在边或顶点，枚举该处完整的仿射包即可，不必求 IV 未知的法向系数。测试向量和面仍须最终通过闭面与可容许性检验。 [Theorem 2.1，IV 及 §4 的替换说明](https://arxiv.org/pdf/math/9909172)

对 $K=\{(t,z_1,z_2):|t|\le1,\ |t|+\max(|z_1|,|z_2|,|z_1-z_2|)\le2\}$，Mathematica 用精确整数法向与右端项枚举可行的三平面交点，从共享顶点枚举边，并计算活跃法向秩。实际得到 18 顶点、30 边、14 面。任一边恰有两个活跃面，其法向秩为 2。$t=\pm1$ 各有 6 个顶点，每顶点有 3 个活跃面；$t=0$ 有 6 个顶点，每顶点有 4 个活跃面。所有顶点的活跃法向秩均为 3。面、边、顶点各取秩为 1、2、3 的独立等式即可钉住仿射包。运行 `wolframscript -file round2_source_faces.wl` 输出 `Facet, edge, vertex affine hulls suffice: True`。这次只核验了有限候选空间的生成步骤。 [精确枚举脚本](round2_source_faces.wl)

## 可以完全跳过驻点分类的全局判定式

Lemma 2.2 保证有临界格代表出现在三组接触集合中。对每一组和每个闭面分配，将所有接触向量约束在相应面内，包括边与顶点。I 另要求三个有一个负号的总和向量均在 $\operatorname{int}K$ 外。II 要求正总和在 $\operatorname{int}K$ 外。III 的正总和已经是第七边界接触点。对每个额外向量，落在 $\operatorname{int}K$ 外等价于它至少满足一个反向的非严格支撑不等式。Lemma 2.3 保证通过上述检查且满秩的基可容许。以两个分支覆盖行列式两种符号，即可用有理系数约束与三次行列式，直接判定是否存在行列式绝对值严格小于目标值的满秩基。亦可先对每一种额外向量的面见证拆成多胞体，在每个多胞体各面的相对内部施加切向驻点条件。两种做法都保留了临界格代表，并同时覆盖 III、IV 和所有多重接触。此处尚未完成所有有界候选的行列式比较。 [Lemma 2.2、2.3](https://arxiv.org/pdf/math/9909172) · [初步面筛查](packing_global_notes.md)
