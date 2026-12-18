# 定理登记总表

> **历史研究登记，草稿。** 英文补充的行号对应[第三轮模拟审阅快照](peer_review/round3_snapshot/supplement_parts/)。[现稿](supplement.pdf)另有扩展，条目评级沿用原登记。

共 113 条。`CHECKED` 54、`NUMERIC_ONLY` 8、`SOURCE_PROVED` 41、`REJECTED` 7、`CONJECTURE` 3。

主文用 \(s\) 表示固定模数，用 \(M\) 表示最大重叠点中心化后的 Fock 最高光子数。实验室截止保留原稿的 \(N\)。迹一缺陷 \(d_{\mathrm{phys}}\) 对应 \(A=1\) 缺陷 \(\widehat D=d_{\mathrm{phys}}/(1+d_{\mathrm{phys}})\)。

本表保留各分册原级并列出总表评级的依据。内部 A/B 分别覆盖数学链与物理规范，具体范围见各条目的链接。Wolfram 日志核对形式等式、符号或有限证书，全空间估计、临界值与极限的论证见解析来源。

重建及校验见 [合并脚本](reproducibility/merge_theorem_registry.py)。另见 [机器可读登记](theorem_registry.json) · [依赖图](dependency_graph.md) · [原创性矩阵](novelty_matrix.md)。

## 评级说明

- `CHECKED` · 命题所需的论证或有限证书已核验
- `SOURCE_PROVED` · 有书面证明，证据范围以条目所列复核为准
- `NUMERIC_ONLY` · 仅有限数值证据
- `CONJECTURE` · 命题或开放问题尚未解决
- `GAP_FOUND` · 所给证明存在缺口
- `REJECTED` · 所陈述命题有反例或明确错误

## 索引

| ID | 命题 | 总表级别 | 分册原级 | 位置 |
| --- | --- | --- | --- | --- |
| [T101](#t101) | Quantitative Wehrl stability and centering | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T102](#t102) | Centered amplitude control and compact directions | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T103](#t103) | Parity, Wigner tails and linearization | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T104](#t104) | Single-mode Jensen kernel and fast radial comparison | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T105](#t105) | Value plane coarea and circle identity | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T106](#t106) | Uniform value-plane Green estimate | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T107](#t107) | Finite-radius energy absorbs the Fock diagonal | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T108](#t108) | Uniform single-mode coherent boundary | `CHECKED` | `CHECKED` | 主结果或主链推论 |
| [T109](#t109) | Gamma-weighted complex slicing and exterior Jensen potential | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T110](#t110) | Uniform multimode circle lemma | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T111](#t111) | Quantitative upper bound at fixed M | `CHECKED` | `CHECKED` | 主结果或主链推论 |
| [T112](#t112) | Sharp displaced coherent-beam families | `CHECKED` | `CHECKED` | 主结果或主链推论 |
| [T113](#t113) | Entanglement and passive mode-support of sharp examples | `CHECKED` | `CHECKED` | 主结果或主链推论 |
| [T114](#t114) | All pure states: fixed-M sharp boundary theorem | `CHECKED` | `CHECKED` | 主结果或主链推论 |
| [T115](#t115) | Tangential obstruction and vanishing extremizing direction | `CHECKED` | `CHECKED` | 主结果或主链推论 |
| [T116](#t116) | Single-photon gap and exclusion of coherent escape in maximization | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T117](#t117) | Exact scalar numerical enclosures and a Green singular value | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T118](#t118) | Floating critical-value diagnostic | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T201](#t201) | 损耗归一化与齐次缺陷换算 | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T202](#t202) | 真空损耗的 Wigner 核和真空交叉项 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T203](#t203) | 纯态中心化、Orlicz 尾及相对紧性 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T204](#t204) | 纯输入的损耗负部一致线性化 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T205](#t205) | 主负区避开一个对数半径圆盘 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T206](#t206) | 衰减权比较 | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T207](#t207) | Q03 固定透射率下的输入缺陷效率 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T208](#t208) | Q04 交叉函数上界 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T209](#t209) | Q04 偶数 Fock 两能级饱和构造 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T210](#t210) | Q04 输入缺陷的精确交叉极限 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T211](#t211) | 输入缺陷的两个迭代极限 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T212](#t212) | 截断扰动的 Gamma 径向支配 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T213](#t213) | Q06 中心化截止斜率小于 1 时效率消失 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T214](#t214) | Q06 中间截止的显式两能级下界 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T215](#t215) | Q06 中心化截止斜率至少 2 恢复锐值 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T216](#t216) | 混态输出缺陷控制输入真空泄漏 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T217](#t217) | 向量 Orlicz 控制与 Wigner 对角尾 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T218](#t218) | 环境取值产生固定损耗的额外高斯衰减 | `CHECKED` | `CHECKED` | 主结果的工具或证书 |
| [T219](#t219) | 固定损耗下输出缺陷效率与超线性速率 | `CHECKED` | `SOURCE_PROVED` | 主结果或主链推论 |
| [T220](#t220) | 位移宇称核与半透射 Husimi 恒等式 | `CHECKED` | `SOURCE_PROVED` | 主结果的工具或证书 |
| [T221](#t221) | 固定损耗的绝对 Wigner 范数上界 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T222](#t222) | 半透射以上有一段全局 Wigner–Husimi 比较 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T223](#t223) | 逃向无穷远的小缺陷负盘和精确正性阈值 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T224](#t224) | 联合损耗及中心化截止的可推直接推论 | `SOURCE_PROVED` | `SOURCE_PROVED` | 审计新增储备；未获第二人独立分析复核 |
| [T225](#t225) | 无条件的高斯衰减系数为正 | `REJECTED` | `REJECTED` | 储备材料 |
| [T226](#t226) | 输出半阶缺陷的近无损联合交叉问题（开放） | `CONJECTURE` | `REJECTED` | 储备材料 |
| [T301](#t301) | 实验室 Fock 定阶锐指数 | `CHECKED` | `CHECKED` | 储备材料 |
| [T302](#t302) | 实验室 Fock 次对数抑制和阶次充分性 | `CHECKED` | `CHECKED` | 储备材料 |
| [T303](#t303) | 实验室真空与单光子子空间的全局极值 | `CHECKED` | `CHECKED` | 储备材料 |
| [T304](#t304) | 有限维分母及截断误差证书 | `CHECKED` | `CHECKED` | 储备材料 |
| [T305](#t305) | 实际最大点中心化的定阶锐指数 | `SOURCE_PROVED` | `CHECKED` | 审计新增储备；未获第二人独立分析复核 |
| [T306](#t306) | 中心化 cutoff 对数阈值的交叉核查 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T307](#t307) | 损耗多项式精确符号与对抗序列 | `CHECKED` | `CHECKED` | 储备材料 |
| [T308](#t308) | 错误的中心化及 Hilbert 后验替代 | `REJECTED` | `REJECTED` | 储备材料 |
| [T309](#t309) | 单模纯态无损有限缺陷超额与匹配余项阶 | `SOURCE_PROVED` | `CHECKED` | 审计新增储备；未获第二人独立分析复核 |
| [T401](#t401) | 数态半阶严格界 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T402](#t402) | 数态四阶矩与奇偶递推证书 | `CHECKED` | `CHECKED` | 储备材料 |
| [T403](#t403) | 真空与单光子相干叠加及其混合 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T404](#t404) | 同类态的位移旋转、概率混合与等号 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T405](#t405) | 莱斯系数与 Wallis 比较 | `CHECKED` | `CHECKED` | 储备材料 |
| [T406](#t406) | 所有高于半阶的真空近邻反例 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T407](#t407) | 高阶有限低能量见证 | `CHECKED` | `CHECKED` | 储备材料 |
| [T408](#t408) | 任意单模态的仿射普适界 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T409](#t409) | 保留相位的宇称界及 Fourier 谐波控制 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T410](#t410) | 独立态双线性系数一的反例 | `REJECTED` | `REJECTED` | 储备材料 |
| [T411](#t411) | 有限纯态的高斯多项式等价式 | `CHECKED` | `CHECKED` | 储备材料 |
| [T412](#t412) | 严格反例的 Fejér 截断与混态传递 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T413](#t413) | 每个固定光子截止的真空严格邻域 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T414](#t414) | 分离相干束的早期充分条件 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T415](#t415) | 有限 Hermite 空间的半阶数值搜索 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T416](#t416) | 半阶原猜想和统一缺陷常数 | `CONJECTURE` | `CONJECTURE` | 储备材料 |
| [T417](#t417) | 单光子固定多项式方向的二阶变分 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T418](#t418) | 513 次多项式严格超过单光子比值且低于一 | `CHECKED` | `CHECKED` | 储备材料 |
| [T419](#t419) | 平方整函数和位移单光子的保真度间隙 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T420](#t420) | 平方类内有限多项式无局部极大 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T421](#t421) | 偶宇称纯态的位移单光子保真度间隙 | `CHECKED` | `CHECKED` | 储备材料 |
| [T422](#t422) | 四种偶宇称远距种子搜索 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T423](#t423) | 数态混合无次数限制的缺陷常数 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T424](#t424) | 重根奇次延伸所需的圆平均界 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T425](#t425) | 所有整数的大次数位移一致极限 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T426](#t426) | 重根从 1 到 64 的统一严格覆盖 | `CHECKED` | `CHECKED` | 储备材料 |
| [T427](#t427) | 固定次数的负二阶性质推广至全空间 | `REJECTED` | `REJECTED` | 储备材料 |
| [T428](#t428) | 任意压缩真空方向的非解析首项 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T429](#t429) | 非解析首项的有限参数严格证书 | `CHECKED` | `CHECKED` | 储备材料 |
| [T430](#t430) | 压缩边界层的可选浮点求积 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T431](#t431) | 任意固定非真空有限 Fock 多项式可严格上升 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T432](#t432) | 非对称复系数环带的严格有限诊断 | `CHECKED` | `CHECKED` | 储备材料 |
| [T433](#t433) | 全空间缺陷比的有限先验上界 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T434](#t434) | 位移后的 F¹ 紧性判据与条件存在 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T435](#t435) | 固定波包的远距分裂公式 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T436](#t436) | 分裂的同型、相干束及阈值判据 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T437](#t437) | 假定极大态存在的驻点与 Wigner 零集 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T438](#t438) | 强收敛的多尺度严格上升与光子矩 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T439](#t439) | 中点缺陷的精确恒等与负部等价 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T440](#t440) | 逐中点比较被二次式反驳 | `REJECTED` | `REJECTED` | 储备材料 |
| [T441](#t441) | 平方多项式及重根族的精确缺陷系数 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T442](#t442) | 原始偶次证书及任意偶次数的大位移 | `CHECKED` | `CHECKED` | 储备材料 |
| [T443](#t443) | 偶数重根大次数的位移一致常数 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T444](#t444) | Laguerre 增长指标的统一端点控制 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T445](#t445) | 一次多项式比值的最大者 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T446](#t446) | Gaussian 单光子轨道上压缩严格降低比值 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T447](#t447) | 任意偶二次多项式的严格比较 | `CHECKED` | `CHECKED` | 储备材料 |
| [T448](#t448) | 多边形零点的平方族数值试探 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T449](#t449) | STFT 约定及连续 Gaussian 窗口搜索等价 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T450](#t450) | Gaussian 窗口搜索的 32 个固定种子 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T451](#t451) | 联合系数及压缩搜索的 36 个端点和假阳性 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |
| [T452](#t452) | 非共振高次扰动的精确分子分母首项 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T453](#t453) | 真空方向退化的连续极限比 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T454](#t454) | 远距任意形状纯高斯束的锐缺陷上界 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T455](#t455) | 压缩态核、圆周能量与对角补偿 | `SOURCE_PROVED` | `SOURCE_PROVED` | 储备材料 |
| [T456](#t456) | 单光子是全态最大者的候选 | `REJECTED` | `REJECTED` | 储备材料 |
| [T457](#t457) | 逃逸和极值路线尚未完成的边界 | `CONJECTURE` | `CONJECTURE` | 储备材料 |
| [T458](#t458) | 相干统一定理配套证书及临界值诊断 | `CHECKED` | `CHECKED` | 储备材料 |
| [T459](#t459) | 逃逸机制的失败变体 | `REJECTED` | `REJECTED` | 储备材料 |
| [T460](#t460) | 相干统一定理的临界值坐标对照 | `NUMERIC_ONLY` | `NUMERIC_ONLY` | 储备材料 |

<a id="t101"></a>

## T101 Quantitative Wehrl stability and centering

Every fixed s >= 1 and f in F^1_s has sqrt(m(f)) <= A(f) and D(f) >= kappa_s (m(f)-T(f)), T(f)=max_a |<K_a,f>|^2. For f != 0, equality D=0 holds exactly for coherent multiples. At A(f)=1 with D0=D(f)>0, T>=1-(1+1/kappa_s)D0; centering at any maximum and dividing by the new constant coefficient yields 1+h with h(0)=grad_C h(0)=0, d=D0/T and m(h)<=d/kappa_s.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　最大重叠处位移且真空系数归一，已有 FNT 定量稳定性。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　定量小缺陷，不需要取极限。
- **原创性初判**　Published stability specialized to this normalization; centering is a direct consequence.
- **物理意义**　把异相缺陷转成相干重叠和中心化扰动质量。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **外部或标准输入**　Frank–Nicola–Tilli, arXiv:2307.14089v3, Theorem 3 and Remark 12.
- **来源**　[coherent_uniform.tex 第 21–28 行](frozen_sources/coherent_uniform.tex#L21-L28) · [coherent_uniform.tex 第 48–57 行](frozen_sources/coherent_uniform.tex#L48-L57) · [coherent_multimode.tex 第 24–36 行](frozen_sources/coherent_multimode.tex#L24-L36) · [coherent_multimode.tex 第 63–84 行](frozen_sources/coherent_multimode.tex#L63-L84) · [coherent.md 第 49–54 行](audit_parts/coherent.md#L49-L54) · [coherent.tex 第 64–102 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L64-L102)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　Frank–Nicola–Tilli Thm. 3 and Rem. 12; A28 [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t102"></a>

## T102 Centered amplitude control and compact directions

For centered 1+h and d=D(1+h)>0, set x=A(1+h)-1 and H=int(sqrt(1+|h|^2)-1) dgamma_s. Then 2x+x^2=d+m(h), H<=2 sqrt(2)x=O_s(d), int min(|h|^2,|h|) <=(1+sqrt(2))H and (int_E|h|)^2<=H(H+2 gamma_s(E)). For L>=0, A_L(h)<=C_s sqrt(d)(sqrt(d)+exp(-L^2/8)), improved to exp(-L^2/4) at s=1; m(h;|z|>L)<=2^s sqrt(m(h)) A_L(h). For d_j->0 the normalized h_j/sqrt(d_j) are relatively compact in F^1_s and all limits g lie in L^2(gamma_s), with no total degrees 0 or 1.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　1+h 已在最大重叠处中心化，d>0；E 为可测集。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　d_j→0 可取强子列；先 j→∞ 后尾半径趋∞。
- **原创性初判**　Auxiliary estimates in local notes.
- **物理意义**　小缺陷的中心化归一扰动稳定，保留远区的必要幅度信息。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T101](#t101)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 59–72 行](frozen_sources/coherent_uniform.tex#L59-L72) · [coherent_uniform.tex 第 199–205 行](frozen_sources/coherent_uniform.tex#L199-L205) · [coherent_multimode.tex 第 86–103 行](frozen_sources/coherent_multimode.tex#L86-L103) · [coherent_multimode.tex 第 338–344 行](frozen_sources/coherent_multimode.tex#L338-L344) · [coherent.md 第 55–60 行](audit_parts/coherent.md#L55-L60) · [coherent.tex 第 102–143 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L102-L143)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T101; A24–A26 [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t103"></a>

## T103 Parity, Wigner tails and linearization

For h,f,g in F^1_s, W_{1+h}=rho_s(1+2 Re h)+W_h, |W_h|<=(2 pi)^(-s)m(h), ||W(f,g)||_1<=2^s A(f)A(g), and int_{|z|>L}|W_h|<=2^(s+1)A(h)A_{L/2}(h). For centered small d and S^2=log(1/d)/8, N(1+h)=2 int(-1-2 Re h)_+ dgamma_s + O_s(d(sqrt(d)+d^(1/256))); exponent 1/128 is valid at s=1. For fixed S first and d_j->0, the error divided by d_j is bounded by C_s e^(-S^2/32) in the limsup; sending S->infinity gives o(d_j).

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　f,g,h∈F¹_s；线性化另需中心化且 d 小。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　移动半径 S²=log(1/d)/8；固定 S 的论证先 d→0 后 S→∞。
- **原创性初判**　Parity/resolution identities are standard and the single-mode unrestricted bound is in Gagatsos Prop. 2. The localized remainder is from the notes.
- **物理意义**　定位 Wigner 负部，分出远区真空干涉和二次扰动的尾。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T101](#t101)、[T102](#t102)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 72 行](frozen_sources/coherent_uniform.tex#L72) · [coherent_uniform.tex 第 75–79 行](frozen_sources/coherent_uniform.tex#L75-L79) · [coherent_uniform.tex 第 205–209 行](frozen_sources/coherent_uniform.tex#L205-L209) · [coherent_multimode.tex 第 105–119 行](frozen_sources/coherent_multimode.tex#L105-L119) · [coherent_multimode.tex 第 256–266 行](frozen_sources/coherent_multimode.tex#L256-L266) · [coherent.md 第 61–66 行](audit_parts/coherent.md#L61-L66) · [coherent.tex 第 139–168 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L139-L168)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T101, T102; A26–A27 [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t104"></a>

## T104 Single-mode Jensen kernel and fast radial comparison

For r>0, K(r)=(2 pi)^(-1) int_r^infty exp(-s^2/2) ds/s has Delta K=rho_1-delta_0, and int K Delta V=int V dgamma_1-V(0) for polynomial-growth subharmonic V. At r>=2, K<=rho_1/r^2 and |Delta log K|<=22. For k=K sigma(r/S)^2 and S>=2 with quintic sigma, -k Delta log k<=33 rho_1 1_{r>S}/S^2 on k>0.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　平面径向 Green 核；次调和 V 多项式增长；S≥2。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　核通量取 r↓0，外区估计在固定 S 上。
- **原创性初判**　Jensen kernel standard; localized curvature arithmetic in source.
- **物理意义**　对一模高斯振幅建立局部化势核。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 81–85 行](frozen_sources/coherent_uniform.tex#L81-L85) · [coherent_uniform.tex 第 112–134 行](frozen_sources/coherent_uniform.tex#L112-L134) · [coherent.md 第 67–72 行](audit_parts/coherent.md#L67-L72) · [coherent.tex 第 169–242 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L169-L242)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　A05–A07, A14–A18; Jensen distribution, analytic L-derivative bounds [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t105"></a>

## T105 Value plane coarea and circle identity

For complex polynomial p with p(0)=0, define ell_b(w)=(Re(conj(b)w)/|b|-|b|)_+, J_lambda(b)=int lambda Delta(ell_b composed with p), b0=-1/2, b_theta=-(1+exp(2i theta))/2. For lambda=k or the Jensen potential G, int_0^pi J_lambda(b_theta)dtheta=int lambda |p'|^2/|1+p|; 4J_G(b0)=2 int(-1-2Re p)_+ q. For b!=0 and nonconstant p, J_k(b)=int |b| sum_{B_t(z)=b} k(z) dt, B_t=p/(1+it), with inverse multiplicity. Constant zero contributes zero.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　每条切片上的多项式 p 满足 p(0)=0，b≠0；G 满足对应 q 的 Jensen 平均恒等式。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　值平面角积分，临界点按分布与弧长换元处理。
- **原创性初判**　Auxiliary circle geometry and coarea method in notes.
- **物理意义**　把一个负投影和所有投影的角平均置于同一比较。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T104](#t104)、[T109](#t109)
- **来源**　[coherent_uniform.tex 第 87–109 行](frozen_sources/coherent_uniform.tex#L87-L109) · [coherent_uniform.tex 第 136–148 行](frozen_sources/coherent_uniform.tex#L136-L148) · [coherent_multimode.tex 第 177–212 行](frozen_sources/coherent_multimode.tex#L177-L212) · [coherent.md 第 73–78 行](audit_parts/coherent.md#L73-L78) · [coherent.tex 第 244–312 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L244-L312)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T104 or T109; A22–A25, A38; distributional chain rule and analytic area formula [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t106"></a>

## T106 Uniform value-plane Green estimate

For the polynomial and cutoff of T105 with -k Delta log k<=Q on k>0, Delta J_k>=-int (B_t)_*(|B_t|Q d^2 z) dt away from b=0. Circle comparison J_k(b0)<= (1/pi) int_0^pi J_k(b_theta)dtheta +(1/(2 pi))int Q I(p), where I(w)=|w| int log^+(|1+it|/|1+it+2w|) dt/|1+it| <=45 min(|w|^2,|w|). This yields the source prefactors 237 rho_1/S^2 and 373 q_s/S^2. First shrink inner Green-test radius epsilon to zero at fixed a<1/2, then let a increase to 1/2.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　k 为非负 C² 截断权，满足 −kΔlog k≤Q 的高斯尾支配。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　先内半径到零、再外半径升至 1/2；平滑先于两个极限。
- **原创性初判**　Core technical lemma in local notes, priority provisional.
- **物理意义**　以统一曲率误差控制中心负部超过边界振幅平均的可能性。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T105](#t105)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 112–171 行](frozen_sources/coherent_uniform.tex#L112-L171) · [coherent_multimode.tex 第 195–230 行](frozen_sources/coherent_multimode.tex#L195-L230) · [coherent.md 第 79–88 行](audit_parts/coherent.md#L79-L88) · [coherent.tex 第 310–365 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L310-L365)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T104, T105, T109; A18–A23; regularized kernel, coarea, uniform scalar splitting [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t107"></a>

## T107 Finite-radius energy absorbs the Fock diagonal

For h in F^1_s with zero total degrees 0 and 1 and S>0, E_S(h)=int_directions int_{|zeta|<=S} G_s |p'_omega|^2 >= (1/4) int_{|z|<=S}|h|^2 dgamma_s = sum_{n>=2}2^(n-2) m(H_n;|z|<=S/sqrt(2)) >= m(h;|z|<=S/sqrt(2)). At S=infinity, E_infty=(1/4) int|h|^2 dgamma_s in extended values. In s=1, E_S=int_{|z|<=S}K|h'|^2.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　中心化 h 无总次数 0、1 项，S>0；用相应 Gamma 径向律。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　S→∞ 时由单调收敛得到完整 Jensen 能量。
- **原创性初判**　Auxiliary interior moment estimate.
- **物理意义**　扣除中心区的正 Husimi 能量，吸收平方 Hilbert 质量。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T104](#t104)、[T109](#t109)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 188–193 行](frozen_sources/coherent_uniform.tex#L188-L193) · [coherent_uniform.tex 第 211–216 行](frozen_sources/coherent_uniform.tex#L211-L216) · [coherent_multimode.tex 第 234–254 行](frozen_sources/coherent_multimode.tex#L234-L254) · [coherent_multimode.tex 第 358 行](frozen_sources/coherent_multimode.tex#L358) · [coherent.md 第 89–94 行](audit_parts/coherent.md#L89-L94) · [coherent.tex 第 367–395 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L367-L395)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T104, T109; A08–A11; Jensen and homogeneous orthogonality [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t108"></a>

## T108 Uniform single-mode coherent boundary

For B_1(delta)=sup{R(f): f in F^1_1, A(f)=1, 0<D(f)<=delta} there exist C<infty and delta_1>0 such that 2/pi<=B_1(delta)<=2/pi+C/log(1/delta) for 0<delta<delta_1. In particular lim_{delta downward 0} B_1(delta)=2/pi. Centered 1+h satisfies the stronger R(1+h)<= (2/pi)(1-m(h)/d)+C(1/log(1/d)+d^(1/128)) for d>0 small. In the trace-one convention, a physical defect threshold δ sets d̂≤δ/(1+δ). The limit and the logarithmic upper-error order therefore agree in the two conventions.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　全单模纯 F¹_1，正有限缺陷，S 随 d 移动时取 d 足够小。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　物理 δ↓0；解析检查可先固定 d 再解除 Fejér 近似。
- **原创性初判**　Candidate new uniform sharp local upper bound and rate. The two-beam example mechanism has prior art.
- **物理意义**　给出纯态统一锐边界与有限缺陷余项。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T101](#t101)、[T102](#t102)、[T103](#t103)、[T104](#t104)、[T106](#t106)、[T107](#t107)、[T112](#t112)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 30–39 行](frozen_sources/coherent_uniform.tex#L30-L39) · [coherent_uniform.tex 第 43–45 行](frozen_sources/coherent_uniform.tex#L43-L45) · [coherent_uniform.tex 第 176–194 行](frozen_sources/coherent_uniform.tex#L176-L194) · [coherent_uniform.tex 第 199–223 行](frozen_sources/coherent_uniform.tex#L199-L223) · [coherent.md 第 95–100 行](audit_parts/coherent.md#L95-L100) · [coherent.tex 第 367–441 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L367-L441)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T101–T107, T112; A27; center-dependent Fejer approximation and moving radius [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t109"></a>

## T109 Gamma-weighted complex slicing and exterior Jensen potential

For integer s>=1 and uniform unit direction omega, gamma_s integrates F by first integrating F(zeta omega) against q_s(zeta)=e^(-u)u^(s-1)/(2 pi Gamma(s)), u=|zeta|^2/2, and then omega. The slice potential G_s(r)=(1/(4 pi)) int_{r^2/2}^infty T_s(y)dy/y, T_s(y)=e^(-y) sum_{j=0}^{s-1}y^j/j!, has Delta G_s=q_s-delta_0. For S>=max(2,2 sqrt(s-1)) and r>=S, G_s<=4q_s/r^2 and Delta log G_s>=-5/2; k=G_s sigma(r/S)^2 has -k Delta log k<=52 q_s 1_{r>S}/S^2 on k>0.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　方向在复单位球面取概率平均；S≥max(2,2√(s−1))。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 s 后取径向界；原点通量取 r↓0。
- **原创性初判**　Standard radial law and Jensen identity; curvature control specific to proof.
- **物理意义**　保留多模的径向概率权，覆盖纠缠态切片。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[coherent_multimode.tex 第 122–174 行](frozen_sources/coherent_multimode.tex#L122-L174) · [coherent.md 第 101–106 行](audit_parts/coherent.md#L101-L106) · [coherent.tex 第 169–242 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L169-L242)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　A01–A06, A12–A18; exact Gamma radial law, logarithm-of-sum curvature identity [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t110"></a>

## T110 Uniform multimode circle lemma

For any fixed integer s>=1, S>=max(2,2 sqrt(s-1)), polynomial slice p(0)=0, and cutoff k of T109, J_k(b0)<=pi^(-1)int_0^pi J_k(b_theta)dtheta + 373/S^2 int_{|zeta|>S} min(|p|^2,|p|) q_s d^2zeta. The coefficient is degree- and dimension-independent once S meets the threshold.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　逐切片多项式 p(0)=0，S 达到与 s 有关的门槛。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　遵循 T106 的两个 Green 核极限。
- **原创性初判**　Auxiliary local circle lemma, extending the source's single-mode approach.
- **物理意义**　为所有方向提供同一弧长平均误差。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T106](#t106)、[T109](#t109)
- **相关条目**　无
- **来源**　[coherent_multimode.tex 第 195–230 行](frozen_sources/coherent_multimode.tex#L195-L230) · [coherent.md 第 107–112 行](audit_parts/coherent.md#L107-L112) · [coherent.tex 第 244–365 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L244-L365)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T105, T106, T109; A18–A23 [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t111"></a>

## T111 Quantitative upper bound at fixed M

For centered 1+h in F^1_s, d=D(1+h)>0 sufficiently small depending on s, R(1+h)<= (2/pi)(1-m(h)/d)+C_s(1/log(1/d)+d^(1/256)). Consequently A=1 and 0<D<=delta imply R<=2/pi+C_s/log(1/delta) for delta>0 small depending on s.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　中心化 h，d>0 小，固定有限 s。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　先令 Fejér 次数增长到 ∞ 取得固定态，再控制 δ↓0。
- **原创性初判**　Candidate novel full-space bound at each fixed M.
- **物理意义**　对所有固定模数纯态给出一致近相干上界。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T101](#t101)、[T102](#t102)、[T103](#t103)、[T107](#t107)、[T110](#t110)
- **相关条目**　无
- **来源**　[coherent_multimode.tex 第 256–288 行](frozen_sources/coherent_multimode.tex#L256-L288) · [coherent.md 第 113–123 行](audit_parts/coherent.md#L113-L123) · [coherent.tex 第 367–441 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L367-L441)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T101–T103, T105, T107, T109–T110; A27; moving radius and Fejer limit with d fixed [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t112"></a>

## T112 Sharp displaced coherent-beam families

For fixed s>=1 set a_0=0, a_j=L e_j, f=K_{a_0}+t sum_{j=1}^s K_{a_j}, t,L>0. For fixed t and L->infinity, A->1+s t, m->1+s t^2, ||W||_1->1+s t^2+(4/pi)P_s(t), D->2P_s(t), P_s(t)=s t+binom(s,2)t^2, and R->2/pi. The positive normalized defect tends to 2P_s(t)/(1+s t)^2. Then t->0 with a diagonal choice L(t) gives a sharp sequence and implies B_s(delta)>=2/pi for every delta>0. The trace-one defect tends to 2P_s(t)/(1+s t²), while the A=1 defect above is d̂.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　固定有限 s，t,L>0，各相干中心位于独立模方向。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　先固定 t>0 令 L→∞，再 t↓0，随后以对角序列满足阈值。
- **原创性初判**　Gagatsos §VI uses a two-beam family and leading interference mechanism. The explicit M+1 family and summed pair limit are local evidence; priority qualified.
- **物理意义**　弱远包干涉实现全部固定模数的锐负体积效率。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 43 行](frozen_sources/coherent_uniform.tex#L43) · [coherent_multimode.tex 第 291–323 行](frozen_sources/coherent_multimode.tex#L291-L323) · [coherent.md 第 124–134 行](audit_parts/coherent.md#L124-L134) · [coherent.tex 第 479–527 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L479-L527)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　A29, A32–A34; exact coherent matrix element, separated Gaussian tails and absolute cosine Fourier mean [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t113"></a>

## T113 Entanglement and passive mode-support of sharp examples

For every fixed s>=2 and every t,L>0, the state f of T112 has Schmidt rank exactly two across every nontrivial bipartition of the specified modes. Under any passive unitary mode rotation it cannot factor as a state in fewer than s modes times vacuum in the remaining modes.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　固定 s≥2，给定模式二分，t,L>0；任意无源酉模旋转。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定有限整数 s≥2
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　支撑与 Schmidt 秩针对每个有限 t,L；锐性极限另见 T112。
- **原创性初判**　Novelty provisional. Example is relative to the specified modal basis for Schmidt rank.
- **物理意义**　给出跨任意给定二分的纯态纠缠锐例，并量化真实活动模数。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T112](#t112)
- **相关条目**　无
- **来源**　[coherent_multimode.tex 第 325–330 行](frozen_sources/coherent_multimode.tex#L325-L330) · [coherent.md 第 135–140 行](audit_parts/coherent.md#L135-L140) · [coherent.tex 第 527–536 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L527-L536)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T112; two local vacuum/nonvacuum pairs are linearly independent; all constant complex directional derivatives are nonzero as functions [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t114"></a>

## T114 All pure states: fixed-M sharp boundary theorem

For every fixed integer s>=1 and all pure Bargmann states in F^1_s normalized by A=1, the supremum over 0<D<=delta satisfies 2/pi<=B_s(delta)<=2/pi+C_s/log(1/delta) for 0<delta<delta_s. Thus its limit as delta decreases to zero is 2/pi. No photon cutoff, arbitrary pure entanglement, s held fixed. In the trace-one convention, a physical defect threshold δ sets d̂≤δ/(1+δ). The limit and the logarithmic upper-error order therefore agree in the two conventions.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　固定任意正整数 s，允许任意纯态模间相关性，正缺陷。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　δ↓0 时固定 s；常数与邻域可依赖 s。
- **原创性初判**　Candidate new relative to Gagatsos global single-mode framing and FNT stability input. No unqualified priority claim.
- **物理意义**　得到纯态近相干统一界以及严格局部的 Wigner–Husimi 比较。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T111](#t111)、[T112](#t112)
- **相关条目**　无
- **来源**　[coherent_multimode.tex 第 23–55 行](frozen_sources/coherent_multimode.tex#L23-L55) · [coherent_multimode.tex 第 284–288 行](frozen_sources/coherent_multimode.tex#L284-L288) · [coherent_multimode.tex 第 291–335 行](frozen_sources/coherent_multimode.tex#L291-L335) · [coherent.md 第 141–146 行](audit_parts/coherent.md#L141-L146) · [coherent.tex 第 45–62 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L45-L62)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T111 + T112; A01–A35 for symbolic substeps [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t115"></a>

## T115 Tangential obstruction and vanishing extremizing direction

At fixed s, let centered 1+h_j have d_j=D(1+h_j)>0 tending to zero. Along a subsequence on which g_j=h_j/sqrt(d_j) tends strongly to g in F^1_s, limsup R<= (2/pi)(1+m(g)-(1/2)int |g|^2 dgamma_s)<=(2/pi)(1-m(g)). First j goes to infinity at fixed S, then S goes to infinity. If R tends to 2/pi along the original sequence, every limit is zero and g_j->0 strongly in F^1_s.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　中心化序列 h_j/√d_j 在 F¹_s 上取强聚点。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　先固定 S 作 j→∞，再作 S→∞；极值序列最终强趋零。
- **原创性初判**　Candidate new equality-sequence obstruction.
- **物理意义**　说明固定切向扰动不能承载锐负性。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T102](#t102)、[T103](#t103)、[T107](#t107)、[T110](#t110)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 176–194 行](frozen_sources/coherent_uniform.tex#L176-L194) · [coherent_multimode.tex 第 338–361 行](frozen_sources/coherent_multimode.tex#L338-L361) · [coherent.md 第 147–152 行](audit_parts/coherent.md#L147-L152) · [coherent.tex 第 443–478 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L443-L478)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T102, T103, T105–T107, T109–T110; A08–A11; compactness, Fatou and ordered limits [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t116"></a>

## T116 Single-photon gap and exclusion of coherent escape in maximization

The normalized single photon tensor vacuum has R_1=(4 exp(-1/2)-2)/(pi/2-1)>2/pi at every fixed s. For any 2/pi<c<R_1, there exists delta_c(s)>0 with R<=c throughout A=1, 0<D<=delta_c(s). Every global maximizing sequence in F^1_s with A=1 has liminf D>0.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　归一化单光子张量 s−1 个真空，并比较同空间纯态全局序列。
- **空间**　Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态，允许任意模间相关性。
- **模数**　固定任意有限整数 s≥1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　选 2/π<c<R₁ 后固定充分小邻域；极大化序列再取 liminf。
- **原创性初判**　One-photon integrals standard; exclusion is a corollary of the new boundary estimate.
- **物理意义**　排除靠缺陷消失得到全局上确界。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T114](#t114)、[T117](#t117)
- **相关条目**　无
- **来源**　[coherent_uniform.tex 第 35–37 行](frozen_sources/coherent_uniform.tex#L35-L37) · [coherent_uniform.tex 第 194–196 行](frozen_sources/coherent_uniform.tex#L194-L196) · [coherent_multimode.tex 第 57–60 行](frozen_sources/coherent_multimode.tex#L57-L60) · [coherent.md 第 153–158 行](audit_parts/coherent.md#L153-L158) · [coherent.tex 第 537–546 行](peer_review/round3_snapshot/supplement_parts/coherent.tex#L537-L546)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T108 or T114; A30–A31, A35–A36 and vacuum tensor factorization [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t117"></a>

## T117 Exact scalar numerical enclosures and a Green singular value

0.63661977<2/pi<0.63661978, 0.74654<R_1<0.74655, R_1-2/pi>0.1099, 33*45/(2 pi)<237 and 52*45/(2 pi)<373. The scalar integral I(-1/2) equals pi^2/8.

总表 `CHECKED`，分册 `CHECKED`。 依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。

- **假设**　标量精确区间与特定 Green 路径；交错级数向外夹逼。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　幂级数/奇数平方和按非负项或有理余项处理。
- **原创性初判**　Technical checks. The exact singular integral is separate from the proof of a uniform estimate.
- **物理意义**　认证单光子与边界的间隙，并核对一个可积奇性。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T458](#t458)
- **来源**　[coherent_uniform.tex 第 230–235 行](frozen_sources/coherent_uniform.tex#L230-L235) · [coherent_multimode.tex 第 226–230 行](frozen_sources/coherent_multimode.tex#L226-L230) · [coherent.md 第 159–164 行](audit_parts/coherent.md#L159-L164)
- **内部复核范围**　[内部 A 分析复核范围 第 28–35 行](peer_review/A_round1.md#L28-L35) · [内部 B 物理与规范复核范围 第 13–27 行](peer_review/B_round1.md#L13-L27)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　T106, T116; A20, A35–A37; alternating rational bounds and analytic t=sinh v substitution [audit.wl](verification_logs/coherent_audit/audit.wl) · [audit.log](verification_logs/coherent_audit/audit.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t118"></a>

## T118 Floating critical-value diagnostic

For h(z)=-8 z^2(z-1)^2 the source reports one-mode J_K(-1/2) from two quadratures as 25.218471003 and 25.218471002, with discrepancy about 4.9e-10. The tested value -1/2 is a critical value at z=1/2.

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　一个固定四次多项式与 b₀=−1/2 的两条积分路径。
- **空间**　复平面 Green/切片辅助问题，作用于 Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；切片与数值诊断为辅助数学对象。
- **模数**　1
- **缺陷**　辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　有限数值求积；不给一般误差界或取极限定理。
- **原创性初判**　One finite floating-point consistency test.
- **物理意义**　数值诊断临界值处物理和平移逆根积分的吻合。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T105](#t105)、[T460](#t460)
- **来源**　[coherent_uniform.tex 第 237 行](frozen_sources/coherent_uniform.tex#L237) · [coherent_uniform_check.py 第 34–69 行](frozen_sources/coherent_uniform_check.py#L34-L69) · [coherent.md 第 165–168 行](audit_parts/coherent.md#L165-L168)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　A38 confirms the algebraic critical point; source Python/SciPy quadratures rerun, independent analytic justification in T105 [audit.wl](verification_logs/coherent_audit/audit.wl) · [coherent_uniform_check.py](frozen_sources/coherent_uniform_check.py) · [audit.log](verification_logs/coherent_audit/audit.log) · [source_python_rerun.log](verification_logs/coherent_audit/source_python_rerun.log)
- **原始分册**　[registry_coherent.json](audit_parts/registry_coherent.json)

<a id="t201"></a>

## T201 损耗归一化与齐次缺陷换算

对迹一态 D=(½∫√q dμ)²−1，N=∫|W|dμ−1=2∫W₋dμ。未归一化纯态 f 对应齐次 D(f)=A(f)²−m(f) 和 Nη(f)=‖W_{Lη(|f⟩⟨f|)}‖₁−m(f)，物理缺陷为 D(f)/m(f)，比例保持不变。

总表 `CHECKED`，分册 `CHECKED`。 依据损耗审计的逐步解析和明确的精确等式证书；CAS 仅供核验计算子步骤。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　本条无正缺陷阈值，只要通道或归一定义成立。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　等式，无极限。
- **原创性初判**　standard
- **物理意义**　固定 Husimi 幅度、Wigner 相空间和二倍负质量的约定。
- **范围备注**　Husimi 的 Bargmann 自变量为 ᾱ，Wigner 自变量为 2ᾱ，两处记 z 时含义由积分决定。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 20–43 行](frozen_sources/loss_cutoff.tex#L20-L43) · [loss_output.tex 第 23–35 行](frozen_sources/loss_output.tex#L23-L35) · [coherent_uniform.tex 第 20–28 行](frozen_sources/coherent_uniform.tex#L20-L28) · [loss.tex 第 1–15 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L1-L15) · [loss.md 第 5–11 行](audit_parts/loss.md#L5-L11)
- **内部复核范围**　[内部 A 分析复核范围 第 13–27 行](peer_review/A_round1.md#L13-L27) · [内部 B 物理与规范复核范围 第 13–33 行](peer_review/B_round1.md#L13-L33)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N01 · N02 · N06 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t202"></a>

## T202 真空损耗的 Wigner 核和真空交叉项

Kη 将输入有符号 Wigner 测度按 z→√ηz+√(1−η)G 推送，其中 G∼γ。Kη 保持质量、固定 γ、压缩全变差；|n⟩⟨0| 乘 η^(n/2)；LηLκ=Lηκ。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 0≤η≤1，Wigner 输入为有限有符号测度时，可直接使用全变差压缩。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　本条无正缺陷阈值，只要通道或归一定义成立。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　η∈[0,1] 精确通道恒等式；端点分别真空与恒等。
- **原创性初判**　established channel identities
- **物理意义**　分离通道作用、相空间尺度和近无损的主项。
- **范围备注**　η=0 为 G 独立于输入，η=1 为恒等核；混态输入若 Wigner 不在 L¹，使用 T220/T221 中的算符证法。
- **本地证明依赖**　[T201](#t201)
- **相关条目**　无
- **外部或标准输入**　Ivan–Sabapathy–Simon, arXiv:1012.4266, Sec. IV
- **来源**　[loss_cutoff.tex 第 54–63 行](frozen_sources/loss_cutoff.tex#L54-L63) · [loss_output.tex 第 63–76 行](frozen_sources/loss_output.tex#L63-L76) · [loss_output.tex 第 101–105 行](frozen_sources/loss_output.tex#L101-L105) · [loss_output.tex 第 161–165 行](frozen_sources/loss_output.tex#L161-L165) · [loss.tex 第 40–43 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L40-L43) · [loss.tex 第 202–209 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L202-L209) · [loss.md 第 16 行](audit_parts/loss.md#L16)
- **内部复核范围**　[内部 A 分析复核范围 第 34–39 行](peer_review/A_round1.md#L34-L39) · [内部 B 物理与规范复核范围 第 19–33 行](peer_review/B_round1.md#L19-L33)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N03 · N04 · F01 (n≤8) [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t203"></a>

## T203 纯态中心化、Orlicz 尾及相对紧性

中心化后 v≤Cd，且 J_h=∫ψ(|h|)dγ=O(d)，ψ(r)=√(1+r²)−1；(∫E|h|dγ)²≤J_h(J_h+2γ(E))。任意 d_j→0 序列，h_j/√d_j 具有 A 范数强收敛子列。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 位移至输入相干重叠最大点后除以真空系数，f=1+h，h(0)=h′(0)=0；d=D(1+h)，v=m(h)，d_in=d/(1+v)；极限 d→0 等价于 d_in→0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　d_j↓0 后选强子列；证明先控制固定球再令其半径趋∞。
- **原创性初判**　reused from lossless boundary proof
- **物理意义**　给出对任意允许纯输入的尾和紧性。
- **范围备注**　均值不等式、Montel 及高斯尾拼接由解析论证证明。
- **本地证明依赖**　[T101](#t101)、[T102](#t102)、[T201](#t201)
- **相关条目**　无
- **外部或标准输入**　Frank–Nicola–Tilli, arXiv:2307.14089v3, Thm. 3 proof Eq. (36)
- **来源**　[loss_cutoff.tex 第 45–52 行](frozen_sources/loss_cutoff.tex#L45-L52) · [coherent_uniform.tex 第 48–72 行](frozen_sources/coherent_uniform.tex#L48-L72) · [loss.tex 第 25–42 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L25-L42) · [loss.md 第 15 行](audit_parts/loss.md#L15)
- **内部复核范围**　[内部 A 分析复核范围 第 28–34 行](peer_review/A_round1.md#L28-L34) · [内部 B 物理与规范复核范围 第 19–33 行](peer_review/B_round1.md#L19-L33)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N06 · O01 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t204"></a>

## T204 纯输入的损耗负部一致线性化

令 Iη(h)=2∫[−1−2Re h(√ηz)]₊dγ。中心化后 Nη(1+h)=Iη(h)+o(d)，误差在 η∈[0,1] 与全部允许中心化输入上一致。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 位移至输入相干重叠最大点后除以真空系数，f=1+h，h(0)=h′(0)=0；d=D(1+h)，v=m(h)，d_in=d/(1+v)；极限 d→0 等价于 d_in→0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　d↓0 时全 η∈[0,1] 均匀；反证子列先固定 S 再 S→∞。
- **原创性初判**　channel extension of lossless linearization
- **物理意义**　固定盘无负部，盘外由紧性统一删除对角项。
- **范围备注**　原文第 68 行误差界补因子 2；o(d) 与其他常数不受影响。
- **本地证明依赖**　[T103](#t103)、[T202](#t202)、[T203](#t203)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 54–68 行](frozen_sources/loss_cutoff.tex#L54-L68) · [coherent_uniform.tex 第 72–79 行](frozen_sources/coherent_uniform.tex#L72-L79) · [loss.tex 第 43–55 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L43-L55) · [loss.md 第 16 行](audit_parts/loss.md#L16)
- **内部复核范围**　[内部 A 分析复核范围 第 32–34 行](peer_review/A_round1.md#L32-L34) · [内部 B 物理与规范复核范围 第 19–33 行](peer_review/B_round1.md#L19-L33)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　[independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t205"></a>

## T205 主负区避开一个对数半径圆盘

若 Re h(w)<−1/2，记 ℓ=log(1/d)，则 |w|²/2≥b(ℓ)=ℓ−log(1+ℓ)−C，C 与允许输入无关。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 位移至输入相干重叠最大点后除以真空系数，f=1+h，h(0)=h′(0)=0；d=D(1+h)，v=m(h)，d_in=d/(1+v)；极限 d→0 等价于 d_in→0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　小中心化 d>0，对全部负部非零点统一定位。
- **原创性初判**　candidate technical contribution, priority provisional
- **物理意义**　对 ψ∘|h| 使用半径 (1+|w|)^−1 的次平均；保住交叉指数和 cutoff 临界斜率中的系数 1。
- **范围备注**　该定位针对真空干涉负区；对完整 Wigner 需 T204。
- **本地证明依赖**　[T203](#t203)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 70–81 行](frozen_sources/loss_cutoff.tex#L70-L81) · [loss.tex 第 57–62 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L57-L62) · [loss.md 第 17 行](audit_parts/loss.md#L17)
- **内部复核范围**　[内部 A 分析复核范围 第 34 行](peer_review/A_round1.md#L34) · [内部 B 物理与规范复核范围 第 41–47 行](peer_review/B_round1.md#L41-L47)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　O04 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t206"></a>

## T206 衰减权比较

0<η≤1 时，换元 w=√ηz 的密度因子是 η^−1 exp[−(η^−1−1)|w|²/2]；因此 Iη≤η^−1 exp[−(η^−1−1)b(ℓ)]I₁。

总表 `CHECKED`，分册 `CHECKED`。 依据损耗审计的逐步解析和明确的精确等式证书；CAS 仅供核验计算子步骤。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 位移至输入相干重叠最大点后除以真空系数，f=1+h，h(0)=h′(0)=0；d=D(1+h)，v=m(h)，d_in=d/(1+v)；极限 d→0 等价于 d_in→0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 d、0<η≤1；联合极限见 T208。
- **原创性初判**　change of variables plus T205
- **物理意义**　交叉上界的 e^(−λ) 来源。
- **范围备注**　η=0 直接用真空，不使用换元；固定损耗结论所需 I₁/d 有界由 T203。
- **本地证明依赖**　[T205](#t205)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 83–90 行](frozen_sources/loss_cutoff.tex#L83-L90) · [loss.tex 第 62–66 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L62-L66) · [loss.md 第 17–18 行](audit_parts/loss.md#L17-L18)
- **内部复核范围**　[内部 A 分析复核范围 第 34 行](peer_review/A_round1.md#L34) · [内部 B 物理与规范复核范围 第 19–27 行](peer_review/B_round1.md#L19-L27)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N05 · C06 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t207"></a>

## T207 Q03 固定透射率下的输入缺陷效率

B(δ,η)=sup_{0<d_in≤δ} Nη/D(f)。对每个固定 η∈[0,1)，lim_{δ↓0} B(δ,η)=0。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 输入缺陷分母；η 先固定。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　先固定 η∈[0,1)，再 δ↓0；η=0 的输入分母域仍非空。
- **原创性初判**　candidate result, priority provisional
- **物理意义**　任意严格损耗均消除纯输入的非零相干边界效率。
- **范围备注**　η=0 时分母为输入缺陷，定义域有非相干态，B=0；无损 η=1 的纯态边界极限为 2/π。
- **本地证明依赖**　[T201](#t201)、[T204](#t204)、[T206](#t206)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 20–27 行](frozen_sources/loss_cutoff.tex#L20-L27) · [loss_cutoff.tex 第 83–88 行](frozen_sources/loss_cutoff.tex#L83-L88) · [loss.tex 第 17–23 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L17-L23) · [loss.md 第 17 行](audit_parts/loss.md#L17)
- **内部复核范围**　[内部 A 分析复核范围 第 23–34 行](peer_review/A_round1.md#L23-L34) · [内部 B 物理与规范复核范围 第 19–23 行](peer_review/B_round1.md#L19-L23)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N05 · O02 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t208"></a>

## T208 Q04 交叉函数上界

在给定联合路径下，limsup B(δ,η)≤(2/π)e^(−λ)，上界对整个缺陷邻域统一。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 δ↓0，η→1，(1−η)log(1/δ)→λ∈[0,∞]，e^(−∞)=0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　δ↓0 且 η→1，(1−η)L_δ→λ∈[0,∞]；先对缺陷邻域取 supremum 再取 limsup。
- **原创性初判**　candidate theorem ingredient, priority provisional
- **物理意义**　d_in≤δ 推出 ℓ≥Lδ−O(δ)，由 b 单调性处理实际输入缺陷远小于 δ 的情况。
- **范围备注**　2/π 上界依赖纯态无损定理；λ=∞ 以 b(Lδ)/Lδ→1 处理，不需要近似乘积的有限有界性。
- **本地证明依赖**　[T108](#t108)、[T204](#t204)、[T206](#t206)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 83–94 行](frozen_sources/loss_cutoff.tex#L83-L94) · [coherent_uniform.tex 第 30–39 行](frozen_sources/coherent_uniform.tex#L30-L39) · [coherent_uniform.tex 第 176–194 行](frozen_sources/coherent_uniform.tex#L176-L194) · [loss.tex 第 57–66 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L57-L66) · [loss.md 第 18 行](audit_parts/loss.md#L18)
- **内部复核范围**　[内部 A 分析复核范围 第 34–39 行](peer_review/A_round1.md#L34-L39) · [内部 B 物理与规范复核范围 第 19–27 行](peer_review/B_round1.md#L19-L27)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N05 · N06 · C06 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t209"></a>

## T209 Q04 偶数 Fock 两能级饱和构造

t→0，k=ceil(log(1/t)+log(1/t)^(3/4))，h_t=t z^(2k)/(2^k k!)。中心化本身成立；d_in=2t+o(t)，Nη/D=(2/π)η^k+o(1) 且余项关于 η∈[0,1] 一致。对每个固定 j≥1，归一化态的 ⟨n̂^j⟩→0。令 t=δ/3 给出有限 λ 的交叉下界。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 δ↓0，η→1，(1−η)log(1/δ)→λ∈[0,∞]，e^(−∞)=0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　显式证明族用 0 与随 δ 增长的 2k 两项；问题本身无硬截断。
- **极限次序**　先选 t 随 δ 下降如 t=δ/3；k 随 t 增长，余项在 η∈[0,1] 一致。
- **原创性初判**　candidate explicit extremizing family, priority provisional
- **物理意义**　倾斜 Gamma 径向概率把 |h| 质量集中在高于干涉阈值的区域，保留角均值 2/π。
- **范围备注**　λ=∞ 时下界仅需非负性；固定阶光子矩小不等于统一光子数硬截断。
- **本地证明依赖**　[T103](#t103)、[T201](#t201)、[T202](#t202)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 98–123 行](frozen_sources/loss_cutoff.tex#L98-L123) · [loss.tex 第 68–80 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L68-L80) · [loss.md 第 19 行](audit_parts/loss.md#L19)
- **内部复核范围**　[内部 A 分析复核范围 第 26–34 行](peer_review/A_round1.md#L26-L34) · [内部 B 物理与规范复核范围 第 41–47 行](peer_review/B_round1.md#L41-L47)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　C01 · C02 · C03 · C04 · C05 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t210"></a>

## T210 Q04 输入缺陷的精确交叉极限

B(δ,η)→(2/π)e^(−λ)。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 δ↓0，η→1，(1−η)log(1/δ)→λ∈[0,∞]，e^(−∞)=0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　δ↓0 与 η→1 联合，(1−η)L_δ→λ∈[0,∞]，e^(−∞)=0。
- **原创性初判**　candidate principal novel result; no exact precedent identified in local check
- **物理意义**　联合损耗–相干尺度的输入分母锐常数，含 λ=0,∞。
- **范围备注**　依赖无损纯态上界；不覆盖以输出缺陷约束的路径和混态输入的锐常数。
- **本地证明依赖**　[T208](#t208)、[T209](#t209)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 28–32 行](frozen_sources/loss_cutoff.tex#L28-L32) · [loss_cutoff.tex 第 90–94 行](frozen_sources/loss_cutoff.tex#L90-L94) · [loss_cutoff.tex 第 118–123 行](frozen_sources/loss_cutoff.tex#L118-L123) · [loss.tex 第 17–23 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L17-L23) · [loss.md 第 18–19 行](audit_parts/loss.md#L18-L19)
- **内部复核范围**　[内部 A 分析复核范围 第 34–39 行](peer_review/A_round1.md#L34-L39) · [内部 B 物理与规范复核范围 第 3–9 行](peer_review/B_round1.md#L3-L9)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　C05 · C06 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t211"></a>

## T211 输入缺陷的两个迭代极限

固定 δ>0，lim_{η↑1}B(δ,η)=B(δ,1)。lim_{η↑1}lim_{δ↓0}B=0，lim_{δ↓0}lim_{η↑1}B=2/π。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 W_f∈L¹ 由双线性 Wigner 界给出。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 δ 取 η↑1 由 L¹ 连续及压缩；比较先 δ↓0 和先 η↑1 的两个迭代极限。
- **原创性初判**　corollary
- **物理意义**　表明固定损耗结果不对 η↑1 一致。
- **范围备注**　固定 δ 的连续性用近上确界态和 L¹ 压缩，无需上确界取到。
- **本地证明依赖**　[T108](#t108)、[T202](#t202)、[T207](#t207)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 96 行](frozen_sources/loss_cutoff.tex#L96) · [coherent_uniform.tex 第 30–35 行](frozen_sources/coherent_uniform.tex#L30-L35) · [loss.tex 第 80 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L80) · [loss.md 第 21 行](audit_parts/loss.md#L21)
- **内部复核范围**　[内部 A 分析复核范围 第 26–34 行](peer_review/A_round1.md#L26-L34) · [内部 B 物理与规范复核范围 第 49–55 行](peer_review/B_round1.md#L49-L55)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　[independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t212"></a>

## T212 截断扰动的 Gamma 径向支配

若 h≠0 是次数≤M 的扰动，F(r)=Eθ ψ(|h(re^{iθ})|)，则 F(r)/r^(2M) 非增。∫_{u≥b}ψ(|h|)dγ≤J_h Pr[Y≥b]，其中 u=|z|²/2，Y∼Gamma(M+1,1)。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 位移至输入相干重叠最大点后除以真空系数，f=1+h，h(0)=h′(0)=0；d=D(1+h)，v=m(h)，d_in=d/(1+v)；极限 d→0 等价于 d_in→0。 M 是输入在 Weyl 中心化后的 Bargmann 次数截断，L=log(1/δ)；0<d_in≤δ；M=0,1 的正缺陷集合为空，非负效率上确界约定为 0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　固定半径比较；支配可用于 M 随 δ 增长的路径。
- **原创性初判**　candidate technical contribution, priority provisional
- **物理意义**　反序多项式和高斯权将任意形状的截断尾替换为一个 Gamma 尾。
- **范围备注**　符号检查仅覆盖标量次调和，Gamma 单调似然比次序用纸笔验证。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 125–136 行](frozen_sources/loss_cutoff.tex#L125-L136) · [loss.tex 第 97–102 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L97-L102) · [loss.md 第 25–27 行](audit_parts/loss.md#L25-L27)
- **内部复核范围**　[内部 A 分析复核范围 第 19–35 行](peer_review/A_round1.md#L19-L35) · [内部 B 物理与规范复核范围 第 41–43 行](peer_review/B_round1.md#L41-L43)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　O01 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t213"></a>

## T213 Q06 中心化截止斜率小于 1 时效率消失

若 limsup M/log(1/δ)<1，则 B_M(δ,1)→0。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 M 是输入在 Weyl 中心化后的 Bargmann 次数截断，L=log(1/δ)；0<d_in≤δ；M=0,1 的正缺陷集合为空，非负效率上确界约定为 0。 无损。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　δ↓0，limsup M/L_δ<1；统一控制 0<d_in≤δ。
- **原创性初判**　candidate cutoff threshold result, priority provisional
- **物理意义**　Gamma 阈值与均值间保持 Ω(log(1/δ)) 的间隙，Chebyshev 尾一致消失。
- **范围备注**　不包含 M/log(1/δ)→1 的边界。
- **本地证明依赖**　[T204](#t204)、[T205](#t205)、[T212](#t212)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 34 行](frozen_sources/loss_cutoff.tex#L34) · [loss_cutoff.tex 第 125–137 行](frozen_sources/loss_cutoff.tex#L125-L137) · [loss.tex 第 97–104 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L97-L104) · [loss.md 第 25–27 行](audit_parts/loss.md#L25-L27)
- **内部复核范围**　[内部 A 分析复核范围 第 19–35 行](peer_review/A_round1.md#L19-L35) · [内部 B 物理与规范复核范围 第 41–43 行](peer_review/B_round1.md#L41-L43)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　C13 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t214"></a>

## T214 Q06 中间截止的显式两能级下界

若 M/L→c∈(1,2)，liminf B_M(δ,1)≥G(c)=2^(2/c)/B(1/2,1−1/c)>0。采用 h=(z/√(2U))^(2k) 而取 2k≤M，可在指定 c 达到该族极限。G(1+)=0，G(2−)=2/π。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 M 是输入在 Weyl 中心化后的 Bargmann 次数截断，L=log(1/δ)；0<d_in≤δ；M=0,1 的正缺陷集合为空，非负效率上确界约定为 0。 无损。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　固定辅助 c′<c，先 δ↓0；再令 c′↑c；c↓1 与 c↑2 是 G 的单侧极限。
- **原创性初判**　candidate lower-bound profile, priority provisional
- **物理意义**　径向边界 u=U+s 形成 Mellin 比值；取内侧辅助斜率再连续逼近可遵守实际 M。
- **范围备注**　公式给的是构造值和全类下界；没有范围 1<c<2 的匹配上界。
- **本地证明依赖**　[T103](#t103)、[T201](#t201)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 139–162 行](frozen_sources/loss_cutoff.tex#L139-L162) · [loss.tex 第 105–139 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L105-L139) · [loss.md 第 28 行](audit_parts/loss.md#L28)
- **内部复核范围**　[内部 A 分析复核范围 第 19–35 行](peer_review/A_round1.md#L19-L35) · [内部 B 物理与规范复核范围 第 41–43 行](peer_review/B_round1.md#L41-L43)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　C04 · C07 · C08 · C09 · C10 · C11 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t215"></a>

## T215 Q06 中心化截止斜率至少 2 恢复锐值

若 liminf M/log(1/δ)≥2，则 B_M(δ,1)→2/π。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 M 是输入在 Weyl 中心化后的 Bargmann 次数截断，L=log(1/δ)；0<d_in≤δ；M=0,1 的正缺陷集合为空，非负效率上确界约定为 0。 无损。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　固定任意 1<c′<2，先 δ↓0 再作 c′↑2；覆盖从低于 2 的比值路径。
- **原创性初判**　candidate logarithmic sufficiency, priority provisional
- **物理意义**　从 c′<2 的构造取 c′↑2，包含 M/L→2 即使从下接近。
- **范围备注**　恢复锐值的最优斜率仅确定在 [1,2]；最简逃逸族需要约 2L 且有次阶超额。
- **本地证明依赖**　[T108](#t108)、[T214](#t214)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 34 行](frozen_sources/loss_cutoff.tex#L34) · [loss_cutoff.tex 第 154–162 行](frozen_sources/loss_cutoff.tex#L154-L162) · [coherent_uniform.tex 第 30–35 行](frozen_sources/coherent_uniform.tex#L30-L35) · [loss.tex 第 127–139 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L127-L139) · [loss.md 第 28–29 行](audit_parts/loss.md#L28-L29)
- **内部复核范围**　[内部 A 分析复核范围 第 19–35 行](peer_review/A_round1.md#L19-L35) · [内部 B 物理与规范复核范围 第 41–43 行](peer_review/B_round1.md#L41-L43)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　C11 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t216"></a>

## T216 混态输出缺陷控制输入真空泄漏

令 T=max q_σ，ρ 位移使输出重叠最大点在原点，p₀=⟨0|ρ|0⟩。则 T=Σ(1−η)^n p_n，η(1−p₀)≤1−T≤Cd。输入纯化缩放写 e+h，m(h)=(1−p₀)/p₀=Oη(d)，输出纯化为 E₀+H，X=Eγ‖E₀+H‖−1=√((1+d)/p₀)−1。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。 固定 η>0，d 足够小。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 η>0，d_out 小；先在输出最大点中心化。
- **原创性初判**　adaptation of quantitative Wehrl and attenuation dilation
- **物理意义**　直接由输出异相数据控制输入真空外质量，不依赖输入缺陷有限。
- **范围备注**　输出最大化点的输入原像按 1/√η 缩放；未用输入 h′(0)=0。
- **本地证明依赖**　[T201](#t201)、[T202](#t202)
- **相关条目**　[T101](#t101)
- **外部或标准输入**　Frank–Nicola–Tilli, arXiv:2307.14089v3, Thm. 3 proof Eq. (36)
- **来源**　[loss_output.tex 第 59–79 行](frozen_sources/loss_output.tex#L59-L79) · [loss.tex 第 149–164 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L149-L164) · [loss.md 第 35 行](audit_parts/loss.md#L35)
- **内部复核范围**　[内部 A 分析复核范围 第 28–34 行](peer_review/A_round1.md#L28-L34) · [内部 B 物理与规范复核范围 第 29–33 行](peer_review/B_round1.md#L29-L33)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　N07 · F03 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t217"></a>

## T217 向量 Orlicz 控制与 Wigner 对角尾

J_H=∫ψ(‖H‖)dγ≤2√2 X；A_H≤Cη√d，A_{H,L}≤Cη√d(√d+e^(−L²/4))。输出扰动对角量 ∫_{|z|>S}|W_H|d²z≤4 A_H A_{H,S/2}。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。 固定 η>0，d 足够小。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 η，d_out↓0；移动盘尾通过任意 L 的定量界控制。
- **原创性初判**　vector extension of scalar tails
- **物理意义**　环境和纯化 Hilbert 空间一次处理。
- **范围备注**　端点换元保留 α=(u+v)/2 的 1/4 与 parity 因子 2；Bargmann 相干振幅的切尾变量不额外除以 2。
- **本地证明依赖**　[T102](#t102)、[T103](#t103)、[T216](#t216)
- **相关条目**　无
- **来源**　[loss_output.tex 第 81–97 行](frozen_sources/loss_output.tex#L81-L97) · [loss_output.tex 第 124–132 行](frozen_sources/loss_output.tex#L124-L132) · [coherent_uniform.tex 第 199–209 行](frozen_sources/coherent_uniform.tex#L199-L209) · [loss.tex 第 165–173 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L165-L173) · [loss.md 第 35–37 行](audit_parts/loss.md#L35-L37)
- **内部复核范围**　[内部 A 分析复核范围 第 32–34 行](peer_review/A_round1.md#L32-L34) · [内部 B 物理与规范复核范围 第 29–33 行](peer_review/B_round1.md#L29-L33)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　O01 · O03 · N01 · O08 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t218"></a>

## T218 环境取值产生固定损耗的额外高斯衰减

对 0<l<1 且 b(l)>0，∫_{|z|>S}ψ(|w|)dγ≤l^−2 e^(−b(l)S²)J_H，b(l)=(1−l²)/2−η(1−l)²/(1−η)。最优 l=2η/(1+η)，bη=(1−η)/(2(1+η))>0。

总表 `CHECKED`，分册 `CHECKED`。 依据损耗审计的逐步解析和明确的精确等式证书；CAS 仅供核验计算子步骤。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。 0<η<1。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 0<η<1。先择 l∈(0,1) 使 b(l)>0；最优选择随 η。
- **原创性初判**　candidate inequality, priority provisional
- **物理意义**　Wigner 干涉可在内缩系统变量处读取，通过环境评估的代价由高斯权支付。
- **范围备注**　b(l)>0 等价于 l>(3η−1)/(1+η)，不能对任意 l∈(0,1) 赋正号。
- **本地证明依赖**　[T217](#t217)
- **相关条目**　无
- **来源**　[loss_output.tex 第 100–122 行](frozen_sources/loss_output.tex#L100-L122) · [loss.tex 第 175–192 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L175-L192) · [loss.md 第 36 行](audit_parts/loss.md#L36)
- **内部复核范围**　[内部 A 分析复核范围 第 43–45 行](peer_review/A_round1.md#L43-L45) · [内部 B 物理与规范复核范围 第 29–33 行](peer_review/B_round1.md#L29-L33)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　O05 · O06 · O07 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t219"></a>

## T219 固定损耗下输出缺陷效率与超线性速率

对任意固定 0<η<1，sup_{0<d≤δ}N(σ)/d→0。若 1/2<η<1，存在依赖 η 的 C,d₀>0，0<d<d₀ 时 N(σ)≤C d^(1+min{1/16,(1−η)/(2(1+η))})。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 0<η<1 后 δ↓0。常数、幂次以及小邻域可依赖 η。
- **原创性初判**　candidate independent result, priority provisional
- **物理意义**　用输出可观测的 Husimi 缺陷，连同混态输入，得到比值为零的锐边界值。
- **范围备注**　幂次只是可用上界；η=0 输出分母域为空；η=1 的 2/π 在这里仅引用纯态结果。
- **本地证明依赖**　[T216](#t216)、[T217](#t217)、[T218](#t218)、[T220](#t220)
- **相关条目**　无
- **来源**　[loss_output.tex 第 37–51 行](frozen_sources/loss_output.tex#L37-L51) · [loss_output.tex 第 100–138 行](frozen_sources/loss_output.tex#L100-L138) · [loss_output.tex 第 142–149 行](frozen_sources/loss_output.tex#L142-L149) · [loss.tex 第 141–200 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L141-L200) · [loss.md 第 35–37 行](audit_parts/loss.md#L35-L37)
- **内部复核范围**　[内部 A 分析复核范围 第 28–34 行](peer_review/A_round1.md#L28-L34) · [内部 B 物理与规范复核范围 第 19–33 行](peer_review/B_round1.md#L19-L33)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　O05 · O08 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t220"></a>

## T220 位移宇称核与半透射 Husimi 恒等式

η>0，W_σ(α)=2Tr[ρD(α/√η)(1−2η)^n̂D(α/√η)†]；η=1/2 时 W_σ(α)=2q_ρ(√2α)，其中 0^0 表示真空特征值 1。η≤1/2 的所有输出 Wigner 非负。

总表 `CHECKED`，分册 `SOURCE_PROVED`。 提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。 本条不限缺陷有限。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　本条无正缺陷阈值，只要通道或归一定义成立。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　η=1/2 代入精确核；η=0 单独处理，η>0 保持位移协变。
- **原创性初判**　established exact precedent
- **物理意义**　半损耗将 Wigner 变成输入 Husimi 的缩放。
- **范围备注**　超过半透射时普适正性失败另见 T223；η=0 的定义单独用真空。
- **本地证明依赖**　[T201](#t201)、[T202](#t202)
- **相关条目**　无
- **外部或标准输入**　Mogilevtsev et al., Phys. Rev. A 79, 053832 (2009), Eq. (31)
- **来源**　[loss_output.tex 第 141–149 行](frozen_sources/loss_output.tex#L141-L149) · [loss.tex 第 202–209 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L202-L209) · [loss.md 第 38 行](audit_parts/loss.md#L38)
- **内部复核范围**　[内部 A 分析复核范围 第 37–39 行](peer_review/A_round1.md#L37-L39) · [内部 B 物理与规范复核范围 第 3–9 行](peer_review/B_round1.md#L3-L9)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　F01/F02 (n≤8) · N01 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t221"></a>

## T221 固定损耗的绝对 Wigner 范数上界

1/2<η<1 时 ‖W_σ‖₁≤η/(1−η)，N(σ)≤(2η−1)/(1−η)，对输入能量无约束。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 储备技术界。loss.md 与英文补充中含解析推导，一审 A/B 未单列独立核验这一全局范数结论。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。 本条不限缺陷有限。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　本条无正缺陷阈值，只要通道或归一定义成立。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　固定 1/2<η<1；Tonelli 后收敛几何和。
- **原创性初判**　direct channel estimate; sharpness and priority unclaimed
- **物理意义**　通过绝对宇称谱的 Tonelli 级数为远离相干边界的缺陷提供控制。
- **范围备注**　发散上界不能推出 η=1 的绝对可积性；本条未主张常数最优。
- **本地证明依赖**　[T220](#t220)
- **相关条目**　[T219](#t219)
- **外部或标准输入**　displaced number-state resolution of identity
- **来源**　[loss_output.tex 第 151–159 行](frozen_sources/loss_output.tex#L151-L159) · [loss.tex 第 209–214 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L209-L214) · [loss.md 第 38–39 行](audit_parts/loss.md#L38-L39)
- **原创性矩阵**　[output-global 第 21 行](novelty_matrix.md#L21)
- **核验记录**　F04 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t222"></a>

## T222 半透射以上有一段全局 Wigner–Husimi 比较

存在 η₀>1/2，使任意 0≤η≤η₀ 和任意迹一输入有 ‖W_σ‖₁≤1+D(σ)。有限相等仅在相干输出发生。近半透射处 sup_{0<d<∞}N/d≤C[(2η−1)/(1−η)]^(1/17)。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 补充材料储备。有桥接论证与原稿定理；一审范围主要是固定输出的局部边界。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 ρ 为任意正迹一算符，包括纯与混态；σ=Lηρ；有限正输出缺陷 d=D(σ) 才取比值。 D=∞ 时按扩展实数处理。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　取 η↓1/2 时对所有有限正输出缺陷先最大化；η₀ 非显式。
- **原创性初判**　candidate new attenuator-output class beyond Wigner-positive range; priority provisional
- **物理意义**　利用输出像嵌套低损耗参考态类和全局 Wigner 范数，证明半透射后仍存在普适严格比较区间。
- **范围备注**　η₀ 非显式且最优范围未知；不宣称覆盖所有透射率。
- **本地证明依赖**　[T219](#t219)、[T220](#t220)、[T221](#t221)
- **相关条目**　无
- **外部或标准输入**　Frank–Nicola–Tilli Eq. (36)
- **来源**　[loss_output.tex 第 53–57 行](frozen_sources/loss_output.tex#L53-L57) · [loss_output.tex 第 161–174 行](frozen_sources/loss_output.tex#L161-L174) · [loss.tex 第 209–214 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L209-L214) · [loss.md 第 39 行](audit_parts/loss.md#L39)
- **原创性矩阵**　[output-global 第 21 行](novelty_matrix.md#L21)
- **核验记录**　F04 · O09 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t223"></a>

## T223 逃向无穷远的小缺陷负盘和精确正性阈值

对 1/2<η≤1，输入 (|0⟩+ε|1⟩)/√(1+ε²) 的 Wigner 负区是圆心 −1/(ε√η)、半径 √((2η−1)/η) 的开盘，且 d_out→0 随 ε→0。对 0<η<1 其输出始终混合，有任意小的正缺陷。普适 Wigner 正性阈值恰为 η=1/2。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 补充材料储备。有局部解析见证及通道阈值核对；保留源册级别。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态迹一输入 ε>0；输出允许混态。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　纯测试输入；严格损耗后输出混合。正性阈值部分适用任意迹一输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　负盘见证的输入限真空—单光子；普适阈值覆盖全部迹一输入。
- **极限次序**　固定 η>1/2，ε↓0 使负盘中心逃远并且输出缺陷趋零。
- **原创性初判**　standard threshold; simple quantitative witness
- **物理意义**　负性存活与局部比值趋零并存。
- **范围备注**　阈值是否存在负性不同于 T222 的全局不等式最大透射率。
- **本地证明依赖**　[T201](#t201)、[T220](#t220)
- **相关条目**　无
- **来源**　[loss_output.tex 第 176–194 行](frozen_sources/loss_output.tex#L176-L194) · [loss.tex 第 216–225 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L216-L225) · [loss.md 第 40 行](audit_parts/loss.md#L40)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　F05 · F06 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t224"></a>

## T224 联合损耗及中心化截止的可推直接推论

增设 B_M(δ,η)。在 T210 的路径上，若 limsup M/L<1 或 λ=∞，B_M→0；若 M/L→c∈(1,2)，liminf B_M≥e^(−λ)G(c)，limsup B_M≤(2/π)e^(−λ)；若 liminf M/L≥2，B_M→(2/π)e^(−λ)。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 审计新增储备。独立损耗审计给出联合证明；未经过另一位模拟同行逐步复核。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 纯态且 A(f)=∫|f|dγ<∞；物理态为 |f⟩⟨f|/m(f)，m(f)=∫|f|²e^(−|z|²)d²z/π。 M 是输入在 Weyl 中心化后的 Bargmann 次数截断，L=log(1/δ)；0<d_in≤δ；M=0,1 的正缺陷集合为空，非负效率上确界约定为 0。 δ↓0，η→1，(1−η)log(1/δ)→λ∈[0,∞]，e^(−∞)=0。
- **空间**　单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。 ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯输入；η<1 的输出一般混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　联合 δ↓0、η→1 及 (1−η)L_δ→λ；全恢复分支再取辅助 c′↑2。
- **原创性初判**　audit-derived consequence, pending manuscript scope and priority
- **物理意义**　利用中间截止构造的径向边界，衰减在这层的密度权趋 e^(−λ)。
- **范围备注**　本条是在审计中补证的直接推论，原笔记没有联合陈述。c=1 与中间范围匹配上界仍未判定。
- **本地证明依赖**　[T202](#t202)、[T206](#t206)、[T210](#t210)、[T213](#t213)、[T214](#t214)、[T215](#t215)
- **相关条目**　无
- **来源**　[loss_cutoff.tex 第 83–94 行](frozen_sources/loss_cutoff.tex#L83-L94) · [loss_cutoff.tex 第 139–162 行](frozen_sources/loss_cutoff.tex#L139-L162) · [loss.md 第 31 行](audit_parts/loss.md#L31)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15) · [IIa 第 13 行](novelty_matrix.md#L13)
- **核验记录**　N05 · C12 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t225"></a>

## T225 无条件的高斯衰减系数为正

若将 loss_output.tex 第 119 行读作所有 l∈(0,1) 都有 b(l)>0，命题为假。

总表 `REJECTED`，分册 `REJECTED`。 仅拒绝 b(l)>0 的全参数读法；采用使 b(l)>0 的 l 后 T218–T219 有效。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 0<η<1，0<l<1。
- **空间**　实参数的高斯权估计。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　标量辅助判断。
- **模数**　1
- **缺陷**　本条讨论 b(l) 的符号，无独立缺陷量。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　无极限，显式有限参数反例。
- **原创性初判**　scope correction
- **物理意义**　η=3/4、l=1/2 给 b(l)=−3/8。
- **范围备注**　加入 b(l)>0 条件；最优 l 与下游定理保持有效。
- **本地证明依赖**　无
- **相关条目**　[T218](#t218)
- **来源**　[loss_output.tex 第 107–122 行](frozen_sources/loss_output.tex#L107-L122) · [loss.tex 第 180–192 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L180-L192) · [loss.md 第 36 行](audit_parts/loss.md#L36)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　O06 · O07 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t226"></a>

## T226 输出半阶缺陷的近无损联合交叉问题（开放）

设 B_out(δ,η)=sup N(L_ηρ)/D(L_ηρ)，上确界遍及任意单模迹一输入、0<D(L_ηρ)≤δ。在 δ↓0、η→1 且 (1−η)log(1/δ)→λ 时，B_out 是否具有路径独立极限以及其函数值均未确定。T210 已证的是输入缺陷交叉。当前材料既未证明输出极限存在，也未排除。

总表 `CONJECTURE`，分册 `REJECTED`。 原分册 REJECTED 指直接换分母的推理。输出缺陷问题本身开放，不能把未经证明的推理当作反例。

- **假设**　单模，ℏ=1；真空环境；η 为功率透射率；α=(x+ip)/√2；dμ=d²α/π；W=2Tr(ρΠ_α)；Wigner 变量 z=2ᾱ；dγ=e^(−|z|²/2)d²z/(2π)。 η→1 同时 δ↓0，约束为输出缺陷。
- **空间**　单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。
- **归一化**　ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。
- **纯态或混态**　任意迹一纯态或混态输入。
- **模数**　1
- **缺陷**　分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。
- **光子截断**　无光子数硬截断；证明中的 S 为相空间局部化半径。
- **极限次序**　联合 δ↓0、η→1；可问是否按 (1−η)L_δ 得到路径独立输出极限。
- **原创性初判**　scope correction
- **物理意义**　主项和可允许邻域对应不同态；T219 的指数随 η↑1 退化。
- **范围备注**　固定 η 的 T219 估计在 η↑1 时退化。未证是否存在路径独立的输出交叉极限。λ=0 的混态无损端点亦无主定理。
- **本地证明依赖**　无
- **相关条目**　[T210](#t210)、[T219](#t219)
- **来源**　[loss_output.tex 第 35–51 行](frozen_sources/loss_output.tex#L35-L51) · [loss_output.tex 第 196 行](frozen_sources/loss_output.tex#L196) · [loss_cutoff.tex 第 20–32 行](frozen_sources/loss_cutoff.tex#L20-L32) · [loss.tex 第 225 行](peer_review/round3_snapshot/supplement_parts/loss.tex#L225) · [loss.md 第 40 行](audit_parts/loss.md#L40)
- **原创性矩阵**　[IIb 第 14 行](novelty_matrix.md#L14)
- **核验记录**　N06 · N07 · O05 [independent_loss.wl](verification_logs/loss_audit/independent_loss.wl) · [independent_loss.log](verification_logs/loss_audit/independent_loss.log)
- **原始分册**　[registry_loss.json](audit_parts/registry_loss.json)

<a id="t301"></a>

## T301 实验室 Fock 定阶锐指数

固定 N≥1，E_N(w)=Σ_{j=0}^N w^j/j!，ρ_N 为 E_N 最近零点模，b_N=(2^N−1)/(N+1)!。令 S_N(δ) 为 0<d_A≤δ 的 P_N 比值上确界，则 δ^(1/(N+1)) log S_N→−ρ_N² b_N^(1/(N+1))/2。E_N(tz) 实现对数首阶；c_1=1/(2√2)，c_2=2^(−1/3)。

总表 `CHECKED`，分册 `CHECKED`。 依据截断分册的解析核查或明确有限证书。储备条目保留其出版范围。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 采用 d_A=D/A²，等同 A=1；实验室 Fock 坐标次数 N 为最高保留光子数。 δ↓0 在 N 固定后进行。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　0<d̂=D/A²；等价于 A=1 的正缺陷。
- **光子截断**　实验室原 Fock 基，未做 Weyl 中心化；N 为源稿的最高光子编号。
- **极限次序**　固定实验室 N，再 δ↓0；不可把次序交换。
- **原创性初判**　源稿结果，最近零点定阶指数暂具新意，未独立认定优先权。
- **物理意义**　揭示下一未保留相干项的阶数控制锐指数。
- **范围备注**　N=0 正缺陷域为空。禁止跨 N 一致使用；实际中心化的固定次数首指数见 T305。
- **本地证明依赖**　[T101](#t101)、[T411](#t411)
- **相关条目**　无
- **外部或标准输入**　相干态乘倍数是 D=0 的唯一非零情形 · 有限阶 Wigner 导数平方公式 · 高斯矩与有限参数子列紧性
- **来源**　[coherent_uniform.tex 第 243–303 行](frozen_sources/coherent_uniform.tex#L243-L303) · [cutoff.md 第 19–46 行](audit_parts/cutoff.md#L19-L46)
- **原创性矩阵**　[lab-fixed 第 22 行](novelty_matrix.md#L22)
- **核验记录**　publication/verification_logs/cutoff_audit/source_replay.txt（27/27，含 1≤N≤8 形式系数与简单零点） · publication/verification_logs/cutoff_audit/cutoff_audit.txt（独立矩与负盘） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [source_replay.txt](verification_logs/cutoff_audit/source_replay.txt) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t302"></a>

## T302 实验室 Fock 次对数抑制和阶次充分性

若 L=log(1/d_A)→∞ 且 N=o(L)，则任意固定 p>0 有 R=o(d_A^p)。构造 P=1+tH_NG_a，a²=8log(1/t)，N=ceil(5a²)，有 d_A∼2t、R→2/π、N/log(1/d_A)→40。先 δ 后 N 的迭代极限为 0，先 N 后 δ 为 2/π。

总表 `CHECKED`，分册 `CHECKED`。 依据截断分册的解析核查或明确有限证书。储备条目保留其出版范围。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 采用 d_A=D/A²，等同 A=1；实验室 Fock 坐标次数 N 为最高保留光子数。 次数可随态变化；下界用 t↓0。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　0<d̂=D/A²；等价于 A=1 的正缺陷。
- **光子截断**　实验室原 Fock 基，未做 Weyl 中心化；N 为源稿的最高光子编号。
- **极限次序**　必要界沿 N=o(log(1/d̂))；构造 t↓0；两个迭代极限分别按顺序取。
- **原创性初判**　源稿定量截断结论。前系数 40 为明确构造；最终稿主阈值有更强中心化充分性。
- **物理意义**　说明实验室有限基由次对数向对数规模过渡。
- **范围备注**　40 非临界或最优常数。没有给出一般实验室基的正效率临界比例。
- **本地证明依赖**　[T101](#t101)、[T103](#t103)、[T108](#t108)
- **相关条目**　无
- **外部或标准输入**　Frank–Nicola–Tilli 定量 Wehrl 稳定性
- **来源**　[coherent_uniform.tex 第 308–367 行](frozen_sources/coherent_uniform.tex#L308-L367) · [coherent_uniform.tex 第 48–72 行](frozen_sources/coherent_uniform.tex#L48-L72) · [cutoff.md 第 47–54 行](audit_parts/cutoff.md#L47-L54)
- **原创性矩阵**　[lab-growth 第 23 行](novelty_matrix.md#L23)
- **核验记录**　publication/verification_logs/cutoff_audit/source_replay.txt（5^N 尾、截断矩形、对数常数） · publication/verification_logs/cutoff_audit/cutoff_audit.txt（加权泊松常数） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [source_replay.txt](verification_logs/cutoff_audit/source_replay.txt) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t303"></a>

## T303 实验室真空与单光子子空间的全局极值

实验室 P_1=span{1,z} 的最大比值为 R_1=(4e^(−1/2)−2)/(π/2−1)，仅单光子的非零倍数取等。每个固定 N≥1 的 M_N 取到，M_N 单调趋全空间上确界；每个 N 存在 K>N 使 M_K>M_N 使用另稿严格上升。

总表 `CHECKED`，分册 `CHECKED`。 依据截断分册的解析核查或明确有限证书。储备条目保留其出版范围。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 不限制缺陷邻域；最后两项在 A=1 的固定有限维球面取最大。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　0<d̂=D/A²；等价于 A=1 的正缺陷。
- **光子截断**　实验室原 Fock 基，未做 Weyl 中心化；N 为源稿的最高光子编号。
- **极限次序**　固定每个 N 先取极大；之后 N↑∞；跨阶严格改善允许 K>N 非相邻。
- **原创性初判**　源稿有限维精确极值，优先权暂未下定论。
- **物理意义**　区分真空邻域极限与全局有限维极值。
- **范围备注**　不推出任何相邻两个 N 的严格性；单光子不能作为全空间极大态。
- **本地证明依赖**　[T301](#t301)、[T412](#t412)、[T431](#t431)
- **相关条目**　[T445](#t445)
- **外部或标准输入**　Rice 均值 · Vandermonde/Wallis · Fejér F¹ 稠密
- **来源**　[coherent_uniform.tex 第 305 行](frozen_sources/coherent_uniform.tex#L305) · [coherent_uniform.tex 第 370–398 行](frozen_sources/coherent_uniform.tex#L370-L398) · [escape_variation.tex 第 34–43 行](frozen_sources/escape_variation.tex#L34-L43) · [cutoff.md 第 55–63 行](audit_parts/cutoff.md#L55-L63)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　publication/verification_logs/cutoff_audit/source_replay.txt（Rice、Wallis、单光子） · publication/verification_logs/cutoff_audit/cutoff_audit.txt（一般卷积系数、奇偶精确递推与严格系数差） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [source_replay.txt](verification_logs/cutoff_audit/source_replay.txt) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t304"></a>

## T304 有限维分母及截断误差证书

对 m(P)=1，Q=Σ |[z^ℓ] (PP″−(P′)²)|²/(ℓ+1)，D≥e^(−6)Q/12。二次态若 0<u≤10^(−6) 则 R<10^(−27)。固定 N 可经实量词消去得到正 v_N 使 Q≥v_Nu^(N+1) 并构造收敛区间极值算法。若 A(f−P)≤ε，取 K=ε(2A(P)+ε)，D(P)>2K 时区间为 (N(P)−3K)_+/(D(P)+2K)≤R(f)≤(N(P)+3K)/(D(P)−2K)。

总表 `CHECKED`，分册 `CHECKED`。 依据截断分册的解析核查或明确有限证书。储备条目保留其出版范围。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 u 是迹一态的非真空概率。传播界对任意纯 F¹ 态和 A 误差证书。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　0<d̂=D/A²；等价于 A=1 的正缺陷。
- **光子截断**　实验室原 Fock 基，未做 Weyl 中心化；N 为源稿的最高光子编号。
- **极限次序**　固定 N 的量词消去和区间算法；近似 ε 只在 D(P)>2K 下使用。
- **原创性初判**　源稿系数证书和连续性推论，未做独立优先权判定。
- **物理意义**　控制近真空消减与有限截断的推断误差。
- **范围备注**　算法未得 N≥2 的精确极值；仅 Hilbert 尾概率不足以替代 A 误差。
- **本地证明依赖**　[T103](#t103)、[T301](#t301)、[T302](#t302)、[T439](#t439)
- **相关条目**　无
- **外部或标准输入**　独立高斯中点差分 · 再生核点值界
- **来源**　[coherent_uniform.tex 第 400–455 行](frozen_sources/coherent_uniform.tex#L400-L455) · [cutoff.md 第 64–74 行](audit_parts/cutoff.md#L64-L74)
- **原创性矩阵**　[lab-growth 第 23 行](novelty_matrix.md#L23)
- **核验记录**　publication/verification_logs/cutoff_audit/source_replay.txt（二次实量词消去、正盘及尾界、分母传播） · publication/verification_logs/cutoff_audit/cutoff_audit.txt（曲率与尾常数） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [source_replay.txt](verification_logs/cutoff_audit/source_replay.txt) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t305"></a>

## T305 实际最大点中心化的定阶锐指数

固定 M≥2，若在真实中心化多项式类取 S_M^cent，则 δ^(1/M) log S_M^cent→−[(2^(M−1)−1)M!]^(1/M)/2，1+t z^M 实现首项。中心化 M≤1 的正缺陷域为空。定义中实际最大点不可由单独 f′(0)=0 替换。

总表 `SOURCE_PROVED`，分册 `CHECKED`。 审计新增储备。截断审计给出解析推导；未经过另一位模拟同行逐步复核。 总表以待独立二审的书面证明评级，分册 CHECKED 原样保留。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 采用迹一输入的物理缺陷 d_in=D/m；存在全局相干重叠最大点，位移到原点后多项式次数不超过 M。 固定 M 后 δ↓0；用 d_A 或 d_in 的首项相同。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　固定中心化 M≥2 再 δ↓0；投影和迹一阈值给同一领项。
- **原创性初判**　独立审计推论，源文未陈述该中心化定阶指数，优先权待确认。
- **物理意义**　给实验室截断和真实中心化截断一个严格对照。
- **范围备注**　同样不跨次数统一；不能代替可变 cutoff 的主定理。
- **本地证明依赖**　[T101](#t101)、[T411](#t411)
- **相关条目**　[T301](#t301)
- **外部或标准输入**　复单项式角正交 · 再生核上界
- **来源**　[coherent_uniform.tex 第 243–303 行](frozen_sources/coherent_uniform.tex#L243-L303) · [loss_cutoff.tex 第 34–47 行](frozen_sources/loss_cutoff.tex#L34-L47) · [cutoff.md 第 77–82 行](audit_parts/cutoff.md#L77-L82)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15) · [lab-fixed 第 22 行](novelty_matrix.md#L22)
- **核验记录**　publication/verification_logs/cutoff_audit/cutoff_audit.txt（中心化权、N=2 常数区别、负盘项） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t306"></a>

## T306 中心化 cutoff 对数阈值的交叉核查

若 limsup M/L_δ<1，上确界趋零。1<c<2 时以 M/L_δ→c 可得下界 2^(2/c)/B(1/2,1−1/c)>0。若 liminf M/L_δ≥2，上确界趋 2/π。Beta 曲线在 c↑2 趋 2/π、c↓1 趋零。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 Q06 在截断分册的交叉核查。总体证明级别以 T213–T215 为主，此条保留分册原级。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 采用迹一输入的物理缺陷 d_in=D/m；存在全局相干重叠最大点，位移到原点后多项式次数不超过 M。 无损；L_δ=log(1/δ)，δ↓0。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。
- **极限次序**　δ↓0 与 M=M(δ)，在全恢复支路上最终把辅助斜率从下方送至 2。
- **原创性初判**　源稿核心结论，独立核查范围与端点；既有文献归属以总文献审计为准。
- **物理意义**　界定截断系数的两侧区间和完整恢复的保证。
- **范围备注**　c=1 端点开放；中间公式是下界；达到完整锐值的最优系数未定。
- **本地证明依赖**　[T213](#t213)、[T214](#t214)、[T215](#t215)
- **相关条目**　[T114](#t114)
- **外部或标准输入**　反序多项式 Gamma 尾比较 · Mellin/Tonelli
- **来源**　[loss_cutoff.tex 第 34–43 行](frozen_sources/loss_cutoff.tex#L34-L43) · [loss_cutoff.tex 第 71–81 行](frozen_sources/loss_cutoff.tex#L71-L81) · [loss_cutoff.tex 第 126–162 行](frozen_sources/loss_cutoff.tex#L126-L162) · [cutoff.md 第 83–92 行](audit_parts/cutoff.md#L83-L92)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　publication/verification_logs/cutoff_audit/cutoff_audit.txt（Mellin 积分、角 Beta、两端极限） · publication/verification_logs/cutoff_audit/numeric_stress.txt（只复核显式构造） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt) · [numeric_stress.txt](verification_logs/cutoff_audit/numeric_stress.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t307"></a>

## T307 损耗多项式精确符号与对抗序列

η∈[0,1] 时有限多项式的输出 Wigner 密度对 γ 为 Σ_j (1−2η)^j |P^(j)(√η z)|²/j!。输出在 η≤1/2 非负，偶数光子真空交叉乘 η^k。固定次数的纯输入无法实现非零联合损耗极限。递增偶数能级见证即使所有固定正阶光子矩趋零仍实现完整联合极限。

总表 `CHECKED`，分册 `CHECKED`。 依据截断分册的解析核查或明确有限证书。储备条目保留其出版范围。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 真空环境，η 为功率透射率。联合极限分子用输出负性、分母用正且有限的迹一输入缺陷。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态；T307 的损耗输出可混合。
- **模数**　1
- **缺陷**　分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。
- **光子截断**　比较实验室固定次与随缺陷增长偶数能级，详见 T209。
- **极限次序**　各固定次数先计算精确通道公式；Q04 则 k 随 δ 增长。
- **原创性初判**　精确符号是标准核的直接推论，安全边界测试。
- **物理意义**　独立核对 η 的平方根、自项负号和半透射端点。
- **范围备注**　常固定光子数矩控制不是硬截断；输出缺陷的联合交叉式未得。
- **本地证明依赖**　[T202](#t202)、[T209](#t209)、[T220](#t220)、[T301](#t301)、[T411](#t411)
- **相关条目**　无
- **外部或标准输入**　真空损耗的 Mehler 核 · 二项式生成函数 · 高斯通道全变差压缩
- **来源**　[loss_cutoff.tex 第 54–62 行](frozen_sources/loss_cutoff.tex#L54-L62) · [loss_cutoff.tex 第 99–123 行](frozen_sources/loss_cutoff.tex#L99-L123) · [coherent_uniform.tex 第 278–283 行](frozen_sources/coherent_uniform.tex#L278-L283) · [cutoff.md 第 93–103 行](audit_parts/cutoff.md#L93-L103)
- **原创性矩阵**　[IIa 第 13 行](novelty_matrix.md#L13) · [III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　publication/verification_logs/cutoff_audit/cutoff_audit.txt（精确符号、η区间、ρ矩形到次数 4） · publication/verification_logs/cutoff_audit/numeric_stress.txt（λ=0,1,2 的目标方向数值） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt) · [numeric_stress.txt](verification_logs/cutoff_audit/numeric_stress.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t308"></a>

## T308 错误的中心化及 Hilbert 后验替代

拒绝把 f′(0)=0 单独当作变动次数类的实际中心化，拒绝由单独 Hilbert 尾概率趋零推断 A 尾趋零。反例分别为去一次项的 H_{ceil(5a²)}G_a 及 f_k=1+w_k/A(w_k)，w_k=z^(2k)/√((2k)!)。

总表 `REJECTED`，分册 `REJECTED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 两序列皆可迹一归一化，a→∞ 或 k→∞。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　0<d̂=D/A²；等价于 A=1 的正缺陷。
- **光子截断**　用增长多项式对中心化与尾估计作反例；无预设统一 cutoff。
- **极限次序**　中心化反例大位移 a→∞；尾反例 k→∞。
- **原创性初判**　独立对抗例，作范围审计，不作优先权声明。
- **物理意义**　锁定两个会改变定理真假的归一化与空间条件。
- **范围备注**　零导数加上真空 Hilbert 扰动足够小即能保证真中心；加权 A 尾有自己的合法证书。
- **本地证明依赖**　无
- **相关条目**　[T101](#t101)、[T302](#t302)
- **外部或标准输入**　再生核点值 · Wallis 二项式渐近
- **来源**　[coherent_uniform.tex 第 344–356 行](frozen_sources/coherent_uniform.tex#L344-L356) · [coherent_uniform.tex 第 449–455 行](frozen_sources/coherent_uniform.tex#L449-L455) · [loss_cutoff.tex 第 46–52 行](frozen_sources/loss_cutoff.tex#L46-L52) · [cutoff.md 第 77–103 行](audit_parts/cutoff.md#L77-L103)
- **原创性矩阵**　[III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　publication/verification_logs/cutoff_audit/cutoff_audit.txt（固定二次错中心、A(w_k) 精确渐近） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t309"></a>

## T309 单模纯态无损有限缺陷超额与匹配余项阶

固定 τ>0，t=e^(−L)，k=ceil(L+τ√L)，h=t z^(2k)/(2^k k!)。则 L(R(1+h)−2/π)→π τ φ(τ)/(12 Φ(τ))>0，其中 φ、Φ 为标准正态密度和分布函数。因此对每个足够小的 δ 存在正缺陷不超过 δ 的态，使 R−2/π≥const/log(1/δ)，与已有单模上界余项阶匹配。

总表 `SOURCE_PROVED`，分册 `CHECKED`。 审计新增储备。截断审计给出解析下界和有限数值压力检查；未经过另一位模拟同行逐步复核。 总表以待独立二审的书面证明评级，分册 CHECKED 原样保留。

- **假设**　单模纯 Bargmann 态，ℏ=1；dγ=e^(−|z|²/2)d²z/(2π)，m 使用 e^(−|z|²)d²z/π，A=∫|f|dγ，D=A²−m，N=‖W‖₁−m，R=N/D 仅对 D>0 定义。 无损；h 的真实中心在原点；L→∞；t=δ/3 可满足 A 归一化或迹一缺陷域。
- **空间**　单模纯态 Bargmann 空间和指定 Fock 多项式类。
- **归一化**　ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。
- **纯态或混态**　纯态。
- **模数**　1
- **缺陷**　0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。
- **光子截断**　问题本身无硬截断；证明族最高光子数为 2k，随 L→∞。
- **极限次序**　固定 τ>0 后 L→∞；对邻域用 t=δ/3，δ↓0。
- **原创性初判**　独立审计新推论，未并入源稿主定理，优先权待确认。
- **物理意义**　排除小正缺陷内的精确上界 2/π，并证单模均匀上界的 1/log 阶不能改为 o(1/log)。
- **范围备注**　未给出最优超额系数，不影响 2/π 的锐极限。
- **本地证明依赖**　[T103](#t103)、[T108](#t108)
- **相关条目**　[T214](#t214)、[T453](#t453)
- **外部或标准输入**　复角均值与负部 · Mellin 差函数在 0<q<2 解析 · Stirling · Gamma 中心极限定理
- **来源**　[coherent_uniform.tex 第 199–223 行](frozen_sources/coherent_uniform.tex#L199-L223) · [loss_cutoff.tex 第 99–123 行](frozen_sources/loss_cutoff.tex#L99-L123) · [loss_cutoff.tex 第 148–162 行](frozen_sources/loss_cutoff.tex#L148-L162) · [cutoff.md 第 105–148 行](audit_parts/cutoff.md#L105-L148)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12) · [III 第 15 行](novelty_matrix.md#L15)
- **核验记录**　publication/verification_logs/cutoff_audit/cutoff_audit.txt（Beta 对数一、二阶导数，Mellin 系数 −π/12，角导数与 Stirling 展开） · publication/verification_logs/cutoff_audit/numeric_stress.txt（s=1，L=20,40,80 数值抽查） [cutoff_audit.wl](verification_logs/cutoff_audit/cutoff_audit.wl) · [cutoff_audit.txt](verification_logs/cutoff_audit/cutoff_audit.txt) · [numeric_stress.txt](verification_logs/cutoff_audit/numeric_stress.txt)
- **原始分册**　[registry_cutoff.json](audit_parts/registry_cutoff.json)

<a id="t401"></a>

## T401 数态半阶严格界

对 n∈ℕ₀，W_n=(1/2)∫₀∞e^(−u/2)|L_n(u)|du，B_n=2^nΓ(1+n/2)^2/n!。W_n≤B_n，n≥1 严格，n=0 等号。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　加权 Cauchy–Schwarz、Laguerre 三项递推。u 的 Wigner/Husimi 两种径向代换见正文；无截断依赖。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　单个 n，定理覆盖 n≥0。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　在已有猜想下给出该整族证明。
- **物理意义**　排除全部单一非真空数态作为半阶猜想的反例。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T402](#t402)
- **相关条目**　无
- **来源**　[proof.tex 第 59–100 行](frozen_sources/proof.tex#L59-L100) · [reserve.md 第 20–29 行](audit_parts/reserve.md#L20-L29)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t402"></a>

## T402 数态四阶矩与奇偶递推证书

M₄(n)=∫u⁴e^(−u)L_n(u)²du=70n⁴+140n³+170n²+100n+24。W_n≤U_n，其中 U_n²=π(3M₄)^(1/4)/(6√2)；B_(n+2)/B_n=(n+2)/(n+1)，(n+2)^8M₄(n)−(n+1)^8M₄(n+2)=2(2n+3)P(n)，P 各系数正；故 U_n/B_n 沿两奇偶序列下降。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T401 证明用四次权；P 系数从低次为 500,3054,8065,11664,10179,5562,1878,360,30。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　任意数态 n。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　方法与代数证书。
- **物理意义**　给出数态全次数比较所需的显式矩与递推证书。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[proof.tex 第 69–98 行](frozen_sources/proof.tex#L69-L98) · [reserve.md 第 30–39 行](audit_parts/reserve.md#L30-L39)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t403"></a>

## T403 真空与单光子相干叠加及其混合

任意单模 span{|0⟩,|1⟩} 内纯态及支撑于此的混态满足 W≤B，只有真空等号。除真空，按相位可写 (R|0⟩+|1⟩)/√(1+R²)，R≥0；归一化的比较等价于 E|U²−1|<(EU)², U=|R+X+iY|。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T404, T405；系数逐项正，R=0 包含纯单光子，真空需另取。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　纯态或混态，支撑于所述两维空间。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　最高 n=1。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　对既有猜想的新特例。
- **物理意义**　控制真空—单光子制备子空间及其混合的半阶缺陷。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T404](#t404)、[T405](#t405)
- **相关条目**　无
- **来源**　[proof.tex 第 36–40 行](frozen_sources/proof.tex#L36-L40) · [proof.tex 第 103–148 行](frozen_sources/proof.tex#L103-L148) · [reserve.md 第 40–49 行](audit_parts/reserve.md#L40-L49)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t404"></a>

## T404 同类态的位移旋转、概率混合与等号

W 凸、B 凹。数态或真空—单光子纯态各自位移、相位旋转，再作任意概率混合，仍有 W≤B；包含所有 Fock 对角态。两端有限时等号恰为单一相干态。扩展实数约定用于无限积分。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　Cauchy–Schwarz 给 Σp_i B_i≤B_ρ，连续分解同理；有限等号要求所有分量逐个取等且 Q_i 几乎处处相同，Husimi 信息完备。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　指定纯态的概率混合，含 Fock 对角态。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　凸性机制为原文已知；混合类等号随特例。
- **物理意义**　把相应纯态比较推广到常用的概率混合制备及位移、相位旋转。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T401](#t401)、[T405](#t405)
- **相关条目**　无
- **来源**　[proof.tex 第 33–56 行](frozen_sources/proof.tex#L33-L56) · [proof.tex 第 98–100 行](frozen_sources/proof.tex#L98-L100) · [reserve.md 第 50–59 行](audit_parts/reserve.md#L50-L59)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　证明见所列原文。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t405"></a>

## T405 莱斯系数与 Wallis 比较

设 λ=R²/2，A=(1+λ)I₀(λ/2)+λI₁(λ/2)，H=∫₀¹(1−v)e^(−v/2)I₀(√(2λv))dv。 (EU)²=(π/2)e^(−λ)A²，E|U²−1|=1+2λ+e^(−λ)H；h₂k=(8k²+4k+1)c_k²，h₂k₊₁=2(2k+1)²c_k²，0≤b_j≤1/[2^j j!(j+1)(j+2)]，c_k=4^(−k)binom(2k,k)。D_j/h_j 各奇偶子序列严格增至 π/2，D_j=2j+1+1/[4(j+1)]。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　h_j=j![λ^j]A²，b_j=j![λ^j]H；Bessel 级数、Vandermonde、Wallis 渐近。对 j=0 单独比较。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　子类证明所用精确恒等式。
- **物理意义**　将真空—单光子子空间的比较化为 Rice 矩及可认证的级数系数。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[proof.tex 第 115–146 行](frozen_sources/proof.tex#L115-L146) · [reserve.md 第 60–69 行](audit_parts/reserve.md#L60-L69)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t406"></a>

## T406 所有高于半阶的真空近邻反例

固定 0<t<1，ψ_(d,t)=(|0⟩+t|d/√2⟩)/√(1+t²+2te^(−d²/4))。先 d→∞，log W→log(1+4t/[π(1+t²)])；Δ_η→二点概率 (1,t²)/(1+t²) 的 Rényi 熵，η=1 用 Shannon，η=∞ 用最大权重。故每个固定 η>1/2（含∞）存在 t 足够小、随后 d 有限但足够大，使 log W>Δ_η；纯态迹距离≤t。半阶时 Δ 的首项是 2t。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　W 包中心 0,d/2,d；|cos| 周期平均 2/π；Husimi 分半平面支配收敛。η∈(0,∞)∖{1} 的极限为 [log(1+t^(2η))−ηlog(1+t²)]/(1−η)。η=1 为 log(1+t²)−t²log(t²)/(1+t²)，η=∞ 为 log(1+t²)。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　比较 log W 和 Rényi-η Husimi 过剩；η 为 Rényi 阶，不是损耗透射率。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　固定 t、η 先 d→∞，再选小 t；存在性回取大而有限 d。
- **原创性初判**　原文提过失效机制，此处以有序极限给出严格证明及迹距离。
- **物理意义**　说明把 Husimi Rényi 阶提高至半阶以上会使原型比较在真空近邻失败。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[proof.tex 第 42 行](frozen_sources/proof.tex#L42) · [proof.tex 第 151–185 行](frozen_sources/proof.tex#L151-L185) · [reserve.md 第 70–79 行](audit_parts/reserve.md#L70-L79)
- **原创性矩阵**　[coherent-multiplet 第 26 行](novelty_matrix.md#L26) · [attribution 第 35 行](novelty_matrix.md#L35)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t407"></a>

## T407 高阶有限低能量见证

固定纯态参数 η=3/4,d=12,t=1/100，Z₀=1+t²+2te^(−36)。W≥[1+t²+t−(1+t²+4t)erfc(3)]/Z₀，Δ_3/4≤4log[(1+t^(3/2)+(t+√t)e^(−12))/Z₀^(3/4)]。因此 log W>0.0098>0.0041>Δ_3/4，⟨N⟩=72t²/Z₀<0.0072。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　最近中心分区、|cos|≥cos²、振幅幂的分项。参数全有限。依赖 T406 标准化。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　比较 log W 和 Rényi-3/4 Husimi 过剩；无损耗。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　d=12、t=.01、η=.75 均固定。
- **原创性初判**　明确有限参数见证。
- **物理意义**　给出有限、低平均光子数的高阶 Rényi 反例。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T406](#t406)
- **相关条目**　无
- **来源**　[proof.tex 第 187–196 行](frozen_sources/proof.tex#L187-L196) · [reserve.md 第 80–89 行](audit_parts/reserve.md#L80-L89)
- **原创性矩阵**　[coherent-multiplet 第 26 行](novelty_matrix.md#L26) · [attribution 第 35 行](novelty_matrix.md#L35)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t408"></a>

## T408 任意单模态的仿射普适界

任意单模密度算符，B<∞ 时 W≤(4/π)B+2(2log2−1)/π，W/B≤(2+4log2)/π=1.519162173…；B→∞ 的比值 limsup≤4/π。B=∞ 以扩展实数理解。上确界仍只定位在 [1,1.519162173…]。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　纯态的位移宇称实部、|cos|绝对收敛 Fourier 级数、T409、T404；相干态给下界 1。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　任意迹一纯态或混态；有限 B 域作比值。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　只对 B→∞ 的推论取极限。
- **原创性初判**　较 Gagatsos 的 2B 改进的普适界。
- **物理意义**　对全态给出弱于猜想的全局可用上界。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T409](#t409)
- **相关条目**　[T404](#t404)
- **来源**　[global_half.tex 第 19–68 行](frozen_sources/global_half.tex#L19-L68) · [global_half.tex 第 129–130 行](frozen_sources/global_half.tex#L129-L130) · [reserve.md 第 90–99 行](audit_parts/reserve.md#L90-L99)
- **原创性矩阵**　[global-bound 第 25 行](novelty_matrix.md#L25)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [global_half.wl](frozen_sources/global_half.wl) · [global_half.txt](verification_logs/reserve_audit/global_half.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t409"></a>

## T409 保留相位的宇称界及 Fourier 谐波控制

c(u)=L(u)e^{iθ(u)}, S=∫L dμ, B=S²/4，v=2z−u，σ=Im(ūv)。W≤(1/2)∬L(u)L(v)|cos(θ(u)−θ(v)−σ)|dμdμ。令 h_k=Le^{2ikθ}，K_kh(u)=∫e^{2ikσ}h(v)dμ(v)，则 ||K_kh||₂=||h||₂/k，余弦谐波积分模≤1/k，Σ_{k≥1}1/[k(4k²−1)]=2log2−1。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　单模纯态；dμ=d²z/π。逐对先取模会牺牲固定中点的相消。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　仿射普适界的核心技术。
- **物理意义**　在宇称积分中保留相位，控制一般态比值的谐波贡献。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[global_half.tex 第 31–68 行](frozen_sources/global_half.tex#L31-L68) · [reserve.md 第 100–109 行](audit_parts/reserve.md#L100-L109)
- **原创性矩阵**　[global-bound 第 25 行](novelty_matrix.md#L25)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [global_half.wl](frozen_sources/global_half.wl) · [global_half.txt](verification_logs/reserve_audit/global_half.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t410"></a>

## T410 独立态双线性系数一的反例

对 a>0,a≠1 及 f_a=(a/π)^(1/4)e^(−ax²/2), f_(1/a)，交叉 Wigner 的 L¹ 除以 √(B_a B_(1/a)) 为 √[2(a²+1)]/(a+1)>1；故该双线性推广错误。各态单独仍满足原猜想。

总表 `REJECTED`，分册 `REJECTED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　归一化单模中心压缩真空，Gaussian 积分；a=1 等号。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　两组各自归一的纯高斯态，比较交叉 Wigner。
- **模数**　1
- **缺陷**　交叉 Wigner 除以两个 Husimi 幅度范数的乘积；本条不取单态缺陷比。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　反例仅打破推广。
- **物理意义**　排除把原猜想直接加强成两个独立态之间的双线性估计。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[global_half.tex 第 70–76 行](frozen_sources/global_half.tex#L70-L76) · [reserve.md 第 110–119 行](audit_parts/reserve.md#L110-L119)
- **原创性矩阵**　[global-bound 第 25 行](novelty_matrix.md#L25)
- **核验记录**　反例或明确限制见原文。 [global_half.wl](frozen_sources/global_half.wl) · [global_half.txt](verification_logs/reserve_audit/global_half.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t411"></a>

## T411 有限纯态的高斯多项式等价式

P(z)=Σ_{n=0}^N c_n z^n/√n!，Z=X+iY，X,Y 独立 N(0,1)。W=E|Σ_{j=0}^N(−1)^j|P^(j)(Z)|²/j!|，B=(E|P(Z)|)²，未归一化依范数平方齐次。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　Bargmann 振幅及生成核 exp(sw+t w̄−st)，w=2 z̄；以无量纲坐标计算。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　任意有限 N。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　光学猜想的精确有限维表达。
- **物理意义**　可在有限 Fock 系数上计算同一半阶缺陷和 Wigner 负体积。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[global_half.tex 第 79–88 行](frozen_sources/global_half.tex#L79-L88) · [reserve.md 第 120–129 行](audit_parts/reserve.md#L120-L129)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [global_half.wl](frozen_sources/global_half.wl) · [global_half.txt](verification_logs/reserve_audit/global_half.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t412"></a>

## T412 严格反例的 Fejér 截断与混态传递

对 A(f)<∞ 的纯态，f_N=Σ_{n≤N}(1−n/(N+1))c_n z^n/√n! 同时在 A 和 Hilbert 范数收敛；||W(g,f)||₁≤2A(g)A(f)，故 W,B,N,D、以及 D>0 时 R 收敛。任意固定 c 的严格 N−cD>0 在足够高有限纯态截断保留；c≥0 的纯态统一界经谱混合成立。对 f=H²，H 的高斯 L² 泰勒截断 H_N 给 A(H_N²−H²)→0，同时在 Bargmann 收敛。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　S(f)=∫|⟨u|f⟩|dμ=2A(f)。卷积旋转强连续；严格不等式可传递，取等唯一性须独立证明。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　纯态近似和严格反例传递；一致界可通过谱分解传给混态。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　Fejér cutoff M，可任意趋无穷。
- **极限次序**　先固定 f，再 M→∞；反例按严格差值传回足够高截断。
- **原创性初判**　多项式稠密与平方子类稠密精确化。
- **物理意义**　允许把严格反例传给有限 Fock 制备，或者把纯态统一界传给统计混合。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T103](#t103)
- **相关条目**　无
- **来源**　[global_half.tex 第 90–95 行](frozen_sources/global_half.tex#L90-L95) · [photon_variation.tex 第 155–173 行](frozen_sources/photon_variation.tex#L155-L173) · [escape_variation.tex 第 19–32 行](frozen_sources/escape_variation.tex#L19-L32) · [reserve.md 第 130–139 行](audit_parts/reserve.md#L130-L139)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　证明见所列原文。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t413"></a>

## T413 每个固定光子截止的真空严格邻域

固定 N≥1 与归一化纯态，δ=√(1−|c₀|²)。若 δ>0 足够小，W−1=O_N(e^(−b_N δ^(−2/N)))，B−1≥c_Nδ^(2N+2)，所以 W<B。常数依 N。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　原多项式正区半径 a_Nδ^(−1/N)；定量 Wehrl + 相干态泊松尾。若相干态离真空大于 δ/2，强度≥δ²/4，用泊松尾关于强度单调补足正文的一项下界。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　固定 N。
- **极限次序**　固定 N≥1，δ↓0。
- **原创性初判**　固定 cutoff 的局部安全区。
- **物理意义**　说明固定实验室硬截止下，真空近邻的负体积相对半阶缺陷很小。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T101](#t101)、[T411](#t411)
- **相关条目**　无
- **来源**　[global_half.tex 第 97–100 行](frozen_sources/global_half.tex#L97-L100) · [reserve.md 第 140–149 行](audit_parts/reserve.md#L140-L149)
- **原创性矩阵**　[lab-fixed 第 22 行](novelty_matrix.md#L22)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [global_half.wl](frozen_sources/global_half.wl) · [global_half.txt](verification_logs/reserve_audit/global_half.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t414"></a>

## T414 分离相干束的早期充分条件

对任意有限相干叠加，D=min_{i≠j}|α_i−α_j|，Aₛ=Σ|c_j|，χ=Σ|c_j|²/Aₛ²。W≤Aₛ²[χ+(1−χ)κ_D]，κ_D≤(2/π)(1+e^(−2D²))；√B≥Aₛ(1−P_D)，P_D=Σ_{ℓ≥1}(2ℓ+3)²e^(−ℓ²D²/8)。D≥8且 χ≤0.9 时 W/B<1；任固定 χ<1 有足够大的 D。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　二维盘堆积 + Husimi 包络重叠 + 高斯相位 Fourier；任意复相位和重合中点允许。这里是旧充分条件，需与主稿较强覆盖去重。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　比较 W/B；陈述中的 D 是相干中心最小间距。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　D≥8 为有限充分条件；另一句是固定 χ<1 后 D→∞。
- **原创性初判**　前序有限分离定理。
- **物理意义**　给定包距及幅度比例时，识别可直接验证的多相干叠加族。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[global_half.tex 第 103–125 行](frozen_sources/global_half.tex#L103-L125) · [reserve.md 第 150–159 行](audit_parts/reserve.md#L150-L159)
- **原创性矩阵**　[coherent-multiplet 第 26 行](novelty_matrix.md#L26)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [global_half.wl](frozen_sources/global_half.wl) · [global_half.txt](verification_logs/reserve_audit/global_half.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t415"></a>

## T415 有限 Hermite 空间的半阶数值搜索

用零填充 STFT、Adam 搜索 W/B，报告前 28 或 60 个 Hermite 基函数、自由/奇/偶/去真空四类共 44 个起点，终点用双精度较大更细网格复算。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　只保留数值流程；报告未给具体端点，目录无该搜索的端点文件；脚本默认 dimension=28、batch=12 等并不自动复现全套。真空附近比值受离散误差影响。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　维数 28 或 60。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　数值探索。
- **物理意义**　有限 Hermite 搜索提供候选态与有限分辨率线索。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[global_half.tex 第 127–130 行](frozen_sources/global_half.tex#L127-L130) · [half_order_search.py 第 14–111 行](frozen_sources/half_order_search.py#L14-L111) · [reserve.md 第 160–169 行](audit_parts/reserve.md#L160-L169)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 未定位能复算历史 44 个起点的端点或输出。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t416"></a>

## T416 半阶原猜想和统一缺陷常数

一般单模 W≤B、其有限多项式等价式对任意次数和系数、以及更强的普适 R≤c<1，均仍开放。等号仅相干态为原猜想的一部分。

总表 `CONJECTURE`，分册 `CONJECTURE`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　不要把 R>R1、双线性/逐点变体反例、有限搜索、或局部控制当作推翻/证明。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　原猜想为任意单模密度算符；纯态等价归约和增强命题见陈述。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　文献原猜想及档案所提加强问题。
- **物理意义**　区分单模全局猜想、等号分类和更强的普适增量缺陷比。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T108](#t108)、[T114](#t114)、[T222](#t222)、[T412](#t412)
- **来源**　[proof.tex 第 33–34 行](frozen_sources/proof.tex#L33-L34) · [proof.tex 第 198 行](frozen_sources/proof.tex#L198) · [global_half.tex 第 129–130 行](frozen_sources/global_half.tex#L129-L130) · [photon_variation.tex 第 146–152 行](frozen_sources/photon_variation.tex#L146-L152) · [escape_variation.tex 第 263–273 行](frozen_sources/escape_variation.tex#L263-L273) · [reserve.md 第 170–179 行](audit_parts/reserve.md#L170-L179)
- **原创性矩阵**　[attribution 第 35 行](novelty_matrix.md#L35)
- **核验记录**　档案未证。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t417"></a>

## T417 单光子固定多项式方向的二阶变分

对任固定多项式 q=Σc_n z^n/√n!，实 t→0，取 c₁=0，F=N−R₁D。F(z+tq)=t²[K₀|c₀+c̄₂/√2|²+Σ_{n≥3}K_n|c_n|²]+o_q(t²)，R 的二次项再除 d₀=π/2−1；K_n=H_n−R₁J_n，H_n=−(−1)^n∫₀¹e^(−u/2)L_n(u)du+e^(−1/2)(n−1)²/n!，J_n=(π/4)2^(−n)binom(2n,n)−1。K₀≈−0.0201990345，K₃≈−0.2931658126，n≥4 有 K_n<−0.59。完整核为复缩放和位移切向 q=αz²−ᾱ 的实张成。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　固定有限次数，多项式尾可控，原点的 1/|z| 局部可积，u=1 的变号边界由隐函数处理；无跨次数统一余项。T428 的上升方向说明固定方向与全空间结论不同。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　任意固定有限 q。
- **极限次序**　先固定 q（含次数），实 t→0。
- **原创性初判**　局部二阶结构，非全局结论。
- **物理意义**　刻画单光子在每个固定有限多项式方向上的局部变分与位移零模。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　[T428](#t428)
- **来源**　[photon_variation.tex 第 15–37 行](frozen_sources/photon_variation.tex#L15-L37) · [reserve.md 第 180–189 行](audit_parts/reserve.md#L180-L189)
- **原创性矩阵**　[photon-variation 第 28 行](novelty_matrix.md#L28)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t418"></a>

## T418 513 次多项式严格超过单光子比值且低于一

P=z+768^(−256)z^513 有 R₁<R(P)<1；直接有 N(P)−R₁D(P)>83e^(−384)。设 U=768,n=513，遗漏对角项负部损失归一化上界 L<1（实际约 5.90×10^(−140)）， annulus 主正增益 G>320，分母代价的上界 <236。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　纯态有限 Fock 支撑 {1,513}，非归一化齐次；对两阈值用独立有限超越比较，避免双精度比值相减。T417 的固定方向局部负性没有被否定。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　支撑 n=1,513。
- **极限次序**　n=513、U=768 固定，无极限。
- **原创性初判**　严格否定单光子全局最大命题；未跨原阈值。
- **物理意义**　给出可有限 Fock 实现、比单光子效率更高的严格见证。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[photon_variation.tex 第 40–70 行](frozen_sources/photon_variation.tex#L40-L70) · [reserve.md 第 190–199 行](audit_parts/reserve.md#L190-L199)
- **原创性矩阵**　[photon-variation 第 28 行](novelty_matrix.md#L28)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t419"></a>

## T419 平方整函数和位移单光子的保真度间隙

任归一化 Bargmann 整函数平方 P，sup_α|⟨D(α)1|P⟩|²≤1−e^(−1)。若 |c₁|²>1−r²e^(−r²)，在 |z|=r 上 Rouché 给恰一零（重数计），与平方矛盾，取 r=1。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　归一化平面 Fock 空间，Weyl 位移保平方（平移及无零指数因子）；一般 squeeze 不一定保平方。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　位移单光子的最大保真度，无正缺陷商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　结构性可观测约束；锐性未知。
- **物理意义**　整函数平方的零点重数限制其与位移单光子的保真度。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[photon_variation.tex 第 102–104 行](frozen_sources/photon_variation.tex#L102-L104) · [photon_variation.tex 第 128–132 行](frozen_sources/photon_variation.tex#L128-L132) · [reserve.md 第 200–209 行](audit_parts/reserve.md#L200-L209)
- **原创性矩阵**　[photon-variation 第 28 行](novelty_matrix.md#L28)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t420"></a>

## T420 平方类内有限多项式无局部极大

令 P=H²，H 首一、d≥1，D(P)>0。U=2n、η=U^((d−n)/2)，Hφ=H+ηe^(iφ)z^n、Pφ=Hφ²。充分大 n 存在相位 φ 使 R(Pφ)>R(P)，A(Pφ−P)→0。平均负部增益 ≳_H U^(2d)e^(−n)，分母代价 O_d(√n U^d e^(−n))。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　n>2d；相位平均保持全空间原有负部，环带内一阶谐波制造增益、二阶趋零；保平方截断见 T412。上确界未知。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　基点与扰动都有限，次数不预设统一上界。
- **极限次序**　固定 H、d，令 n→∞；相位由平均选择。
- **原创性初判**　平方子类的逃逸改进，与一般有限态定理相互补充。
- **物理意义**　平方子类内可用弱高次数项提升有限多项式的比值。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T412](#t412)
- **相关条目**　无
- **来源**　[photon_variation.tex 第 106–124 行](frozen_sources/photon_variation.tex#L106-L124) · [photon_variation.tex 第 169–173 行](frozen_sources/photon_variation.tex#L169-L173) · [reserve.md 第 210–219 行](audit_parts/reserve.md#L210-L219)
- **原创性矩阵**　[photon-variation 第 28 行](novelty_matrix.md#L28)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t421"></a>

## T421 偶宇称纯态的位移单光子保真度间隙

对任何归一化偶态（含其Gaussian压缩），与任意 D(α)|1⟩ 的保真度≤max_{v≥0}(1+(4v−1)e^(−2v))/2=(1+2e^(−3/2))/2<0.724，v=|α|²。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　偶投影+Cauchy–Schwarz，压缩保宇称；不同于仅平方态的更强 T419。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　与任意位移单光子的最大保真度，无正缺陷商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　数值种子的物理分离证书。
- **物理意义**　偶宇称制备与任何位移单光子保持定量的保真度间隔。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T419](#t419)
- **来源**　[photon_variation.tex 第 127–132 行](frozen_sources/photon_variation.tex#L127-L132) · [reserve.md 第 220–229 行](audit_parts/reserve.md#L220-L229)
- **原创性矩阵**　[photon-variation 第 28 行](novelty_matrix.md#L28)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t422"></a>

## T422 四种偶宇称远距种子搜索

66 个种子：带相位高斯梳 12、旋转对称光子数叠加 18、Kerr 偶态 12、H² 24。|log u|≤2、|v|≤3。步长 .070/.035 最大终点依次 .64426/.64423、.72646/.72641、.67978/.67962、.72295/.72288。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　环和 Kerr 各截到 n=45；H 取次数 3,5,8,11 及相应固定宇称；梳与压缩结果在连续波函数网格上算。零填充 STFT，组最佳才用 .035。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　环及 Kerr 最高 45，随机 H 次数 3,5,8,11，其他为连续波函数。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　实证范围有意远离单光子轨道。
- **物理意义**　扫描有限偶宇称种子及压缩，不提供连续参数上的上界。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[photon_variation.tex 第 134–144 行](frozen_sources/photon_variation.tex#L134-L144) · [structured_far.py 第 11–66 行](frozen_sources/structured_far.py#L11-L66) · [reserve.md 第 230–239 行](audit_parts/reserve.md#L230-L239)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 历史搜索结果；未重新优化全部 66 种。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t423"></a>

## T423 数态混合无次数限制的缺陷常数

任意单模 Fock 对角态或任意位移数态的概率混合，有 W−1≤c(B−1)，c=max{U₁/B₁,U₂/B₂}=0.9673105158…<1。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　由 T401–T404，n≥1 时 (W_n−1)/(B_n−1)≤U_n/B_n；谱外任意位移及积分混合同样成立（有限右端时非平凡）。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　Fock 对角态或位移数态的概率混合。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　较数态 W≤B 更强但针对同一子类。
- **物理意义**　为 Fock 对角态及位移数态混合给出严格低于 1 的统一缺陷效率。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T402](#t402)、[T404](#t404)
- **相关条目**　无
- **来源**　[photon_variation.tex 第 146–152 行](frozen_sources/photon_variation.tex#L146-L152) · [proof.tex 第 59–100 行](frozen_sources/proof.tex#L59-L100) · [reserve.md 第 240–249 行](audit_parts/reserve.md#L240-L249)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [verify.wl](frozen_sources/verify.wl) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t424"></a>

## T424 重根奇次延伸所需的圆平均界

对 p=n/2、m=⌊p⌋、w∈ℂ,r≥0，Eθ|w+re^(iθ)|^(2p)≥Σ_{j=0}^m binom(p,j)²|w|^(2p−2j)r^(2j)，n 偶等号。代入 w=(M−a)²,r=|D_gauss|² 得重根多项式缺陷系数下界，w_{n,j}=binom(n/2,j)²/binom(n,2j)=c_j c_(p−j)/c_p，c_s=Γ(s+1/2)/(√πΓ(s+1))。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　对奇次磨光后迭代圆均值 Laplacian 公式，第 m+1 次 Laplacian 为非负可积奇性 ∝|w|^(−1)，无点质量；T439–T444。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　把偶次精确公式推进到奇次下界。
- **物理意义**　重根整函数的圆平均下界在奇次中保留可控正缺陷。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T439](#t439)
- **相关条目**　无
- **来源**　[photon_variation.tex 第 178–193 行](frozen_sources/photon_variation.tex#L178-L193) · [reserve.md 第 250–259 行](audit_parts/reserve.md#L250-L259)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t425"></a>

## T425 所有整数的大次数位移一致极限

lim_{n→∞} sup_{a∈ℂ} R((z−a)^n)=8Γ(3/4)²/π^(5/2)=0.6867250604…<1，含奇偶；故所有充分大 n 严格成立。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T424、T443、T444。外部依赖 Aptekarev–Tulyakov 2015 Laguerre L^p 渐近，参数 α=0,p_paper=1/2,β=k，仅限固定 k；增长 k 另证。a=0 给匹配下界。没有显式 n₀。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　每个 n 为有限次数，n 无界。
- **极限次序**　固定指标和增长指标分段，最终 n→∞ 前对 a 取全复平面上确界。
- **原创性初判**　统一根位置的渐近，奇次为后续延伸。
- **物理意义**　在所有零点位置上，高次重根族的最大效率仍严格低于 1。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T424](#t424)、[T443](#t443)、[T444](#t444)
- **相关条目**　无
- **外部或标准输入**　Aptekarev–Tulyakov 的固定指标 Laguerre Lᵖ 渐近；随阶增长的指标由 T444 控制。
- **来源**　[photon_variation.tex 第 187–198 行](frozen_sources/photon_variation.tex#L187-L198) · [midpoint.tex 第 135–187 行](frozen_sources/midpoint.tex#L135-L187) · [reserve.md 第 260–269 行](audit_parts/reserve.md#L260-L269)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t426"></a>

## T426 重根从 1 到 64 的统一严格覆盖

对每个整数 2≤n≤64 及所有 a∈ℂ，W((z−a)^n)<B((z−a)^n)。n=1 由 T445。 n=3,5 的直接逐项证书不够，另乘 e^λ，用精确 Rice 半整数矩卷积覆盖小指标、二项卷积正枢轴和单调性覆盖剩余。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　有理符号根隔离、向外取整负部积分、全 k 尾界；奇次负环由 y=0 开始。n>64 到 n₀ 的任意根位置尚未统一验证。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　最高次数 64。
- **极限次序**　固定有限次数范围，全部 a 与无穷 k 系数均覆盖。
- **原创性初判**　有限但覆盖连续参数、兼容无限泊松指标的证书。
- **物理意义**　严格覆盖有限一段光子次数以及连续的根位置。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T424](#t424)、[T441](#t441)、[T445](#t445)
- **相关条目**　[T442](#t442)
- **来源**　[photon_variation.tex 第 200 行](frozen_sources/photon_variation.tex#L200) · [midpoint_certificate.py 第 20–174 行](frozen_sources/midpoint_certificate.py#L20-L174) · [reserve.md 第 270–279 行](audit_parts/reserve.md#L270-L279)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 本轮 --extended 通过，4183 条主要有限索引，外加尾界与低奇次二重级数。 [midpoint_certificate.py](frozen_sources/midpoint_certificate.py) · [midpoint_certificate.txt](verification_logs/reserve_audit/midpoint_certificate.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t427"></a>

## T427 固定次数的负二阶性质推广至全空间

反例 q=e^(3z²/8)，对任意足够小实 ε≠0，R(z+εq)→R₁，且 [R−R₁]/ε²→+∞。全空间固定物理方向不能照搬 T417 的有限多项式二次式。

总表 `REJECTED`，分册 `REJECTED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　β=3/4，ε=L e^(−βL²/2)，|Re z|≈L 负带；对角误差 O(ε²)；ε↦−ε 不变。由 T428 可替代并加强。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　固定 β=3/4 与 q，ε→0（L→∞）。
- **原创性初判**　固定非多项式方向反例。
- **物理意义**　固定压缩方向足以展示单光子有限次数二阶展开失去全空间适用性。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T417](#t417)、[T428](#t428)
- **相关条目**　无
- **来源**　[photon_variation.tex 第 73–99 行](frozen_sources/photon_variation.tex#L73-L99) · [escape_variation.tex 第 89–104 行](frozen_sources/escape_variation.tex#L89-L104) · [reserve.md 第 280–289 行](audit_parts/reserve.md#L280-L289)
- **原创性矩阵**　[squeeze-response 第 30 行](novelty_matrix.md#L30)
- **核验记录**　反例或明确限制见原文。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t428"></a>

## T428 任意压缩真空方向的非解析首项

固定实 1/2<β<1，q=e^(βz²/2)，f=z+εq，ε∈ℂ。取|ε|=Le^(−βL²/2)的大根 L→∞，令 p=1/β，Kβ=β[2(1−β)]^p Γ((1+p)/2)/(π(1−β)Γ(1+p/2))。R(f)−R₁=(Kβ/d₀)Le^(−L²/2)(1+Oβ(1/L))∼(Kβ/d₀)|ε|^p[(2/β)log(1/|ε|)]^((1−p)/2)，余项对 arg ε 一致。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　位移宇称实部、z↦−z 配对、精确 t=(x²−L²)/2 换元、阈值 Mellin 积分后余弦幂平均；ΔA=O(e^(−L²/2))；q 物理可归一化。β=1/2 对角误差不同阶，β=1 失去 Bargmann 可积性。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　固定 β∈(1/2,1)，|ε|↓0，L 为大解；arg ε 一致。
- **原创性初判**　非解析增长系数，不能省对数因子。
- **物理意义**　压缩真空耦合到单光子可产生比二次项强的非解析远尾贡献。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 89–156 行](frozen_sources/escape_variation.tex#L89-L156) · [reserve.md 第 290–299 行](audit_parts/reserve.md#L290-L299)
- **原创性矩阵**　[squeeze-response 第 30 行](novelty_matrix.md#L30)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t429"></a>

## T429 非解析首项的有限参数严格证书

β=3/4、L=10^6、S=Le^(−L²/2)时，任意相位有 .6820<(R−R₁)/S<.6826。β=3/5,2/3,3/4,9/10 对 Kβ/d₀ 分别得有理外包 [.54738,.54755]、[.59865,.59883]、[.68219,.68239]、[.91628,.91652]。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　误差来自紧区及对角、两积分上界 50/L 和 700/L²、非恒定 Fourier 模和分母误差；使用精确 Machin π、整数根、8192 区间左右 Riemann 和。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　L=10^6 的有限 s 证书，夹逼覆盖全相位。
- **原创性初判**　有严格误差的有限演示；普通双精度能失真。
- **物理意义**　在明确的固定尺度与全部扰动相位上给出可复算的非解析项证书。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T428](#t428)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 124–164 行](frozen_sources/escape_variation.tex#L124-L164) · [escape_variation.tex 第 246–261 行](frozen_sources/escape_variation.tex#L246-L261) · [escape_check.py 第 11–86 行](frozen_sources/escape_check.py#L11-L86) · [escape_check.py 第 113–175 行](frozen_sources/escape_check.py#L113-L175) · [reserve.md 第 300–309 行](audit_parts/reserve.md#L300-L309)
- **原创性矩阵**　[squeeze-response 第 30 行](novelty_matrix.md#L30)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [escape_check.py](frozen_sources/escape_check.py) · [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_check.txt](verification_logs/reserve_audit/escape_check.txt) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t430"></a>

## T430 压缩边界层的可选浮点求积

β=3/4，L=8,16,32，逃逸分子/S 的细网格估计 .460986,.411223,.395259，解析极限 .389448；β=.9 得 .906912,.670611,.568635，极限 .523076。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　数值只积分逃逸交叉部分，排除原点附近的变号和对角项；不是完整 R，也没有严格网格误差。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　固定各 β 的有限 L 网格诊断，解析极限另见 T428。
- **原创性初判**　换元/收敛诊断。
- **物理意义**　有限尺度数值可显示向解析边界层极限接近的趋势。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T428](#t428)
- **来源**　[escape_variation.tex 第 259–261 行](frozen_sources/escape_variation.tex#L259-L261) · [escape_check.py 第 142–175 行](frozen_sources/escape_check.py#L142-L175) · [reserve.md 第 310–319 行](audit_parts/reserve.md#L310-L319)
- **原创性矩阵**　[squeeze-response 第 30 行](novelty_matrix.md#L30)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 [escape_quadrature.txt](verification_logs/reserve_audit/escape_quadrature.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t431"></a>

## T431 任意固定非真空有限 Fock 多项式可严格上升

固定 P=p_d z^d+⋯、d≥1，U=3n/2，g=U^((d−n)/2)e^(iφ)z^n。常数 c_P,C_P>0,n₀(P)，对 n≥n₀、所有 φ 有 ΔN≥c_P U^d e^(−U/2), |ΔD|≤C_P U^(d/2)e^(−U/2)，A(g)→0，故 R(P+g)>R(P)。任意位移等价有限 Fock 支撑态也无局部最大；若非恒定有限态恰 W=B，附近将存在严格反例。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　F¹ 中的全空间可增次数扰动，归一化后 Hilbert 和迹距离也近。环带 u=U+h；交叉首项 (1−n/u)^d；固定盘、对角与 Husimi 线性项分别用超指数、Stirling、根因子 Laurent 系数压低。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　基点有限，新次数任意足够大。
- **极限次序**　固定 P，n→∞，对任 φ 一致。
- **原创性初判**　严格扩展单光子逃逸见证到任意局部多项式。
- **物理意义**　每个非真空有限光子支撑纯态均可由更远的高次环带严格改善。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 19–84 行](frozen_sources/escape_variation.tex#L19-L84) · [reserve.md 第 320–329 行](audit_parts/reserve.md#L320-L329)
- **原创性矩阵**　[escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t432"></a>

## T432 非对称复系数环带的严格有限诊断

P=z²+(1+i)z+2i，n=2^20，U=3n/2，h∈[14,15]，固定相对相位余弦≤−3/4 时 (T_P+2Re C(g,P))/u²<−1.70067。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　精确有理下界/误差；保存实际外包严格余量 [1.70067,1.70068]。只检查去掉扰动自项的该环带，非完整 R。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　n=2^20 固定，h 在完整实区间。
- **原创性初判**　可复核非对称环带实例。
- **物理意义**　检验非对称复系数态的有限环带上是否出现负 Wigner 干涉。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 86 行](frozen_sources/escape_variation.tex#L86) · [escape_check.py 第 97–110 行](frozen_sources/escape_check.py#L97-L110) · [reserve.md 第 330–339 行](audit_parts/reserve.md#L330-L339)
- **原创性矩阵**　[escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 [escape_check.py](frozen_sources/escape_check.py) · [escape_check.txt](verification_logs/reserve_audit/escape_check.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t433"></a>

## T433 全空间缺陷比的有限先验上界

M=sup_{f∈F¹,D>0} R(f)≤32(1+1/κ)<∞，κ>0 是定量 Wehrl 导出的常数。位移至最大相干重叠并缩放 f=1+h、h(0)=0，有 D≥κm(h)、N≤32(D+m(h))；纯态上确界和混合态一致。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　定量广义 Wehrl 定理取 −√u；次调和比较 H=E(√(1+|h|²)−1)≤2√2(A(f)−1)；真空交叉估计。D→0 仍可控，远弱于阈值 1。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　纯态全空间并经谱混合控制混态。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　首次在本档消除弱界除 D 的退化奇性。
- **物理意义**　虽未证明系数 1，全空间 Wigner–Husimi 缺陷比较至少有有限系数。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T101](#t101)、[T412](#t412)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 166–192 行](frozen_sources/escape_variation.tex#L166-L192) · [reserve.md 第 340–349 行](audit_parts/reserve.md#L340-L349)
- **原创性矩阵**　[global-bound 第 25 行](novelty_matrix.md#L25)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t434"></a>

## T434 位移后的 F¹ 紧性判据与条件存在

齐次规一 A(f_j)=1，给定逐项 Weyl 位移后的序列，F¹ 相对紧当且仅当 lim_{s→∞} sup_j∫_{|z|>s}|f_j|dγ=0。若某极大化序列有这种紧化且 liminf D>0，则存在纯态极大者，任何位移都具有无限 Fock 支撑。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　Montel + 径向尾一致可积；T431 排除有限支撑赢家。最优序列两条件能否同时满足、最优者存在性均开放。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　逐项选位移后，先对 j 取 sup，再 s→∞。
- **原创性初判**　条件性极值论。
- **物理意义**　把全局最优态的存在归约为位移后的振幅紧化及缺陷下界。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T103](#t103)、[T431](#t431)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 194–198 行](frozen_sources/escape_variation.tex#L194-L198) · [escape_variation.tex 第 263–271 行](frozen_sources/escape_variation.tex#L263-L271) · [reserve.md 第 350–359 行](audit_parts/reserve.md#L350-L359)
- **原创性矩阵**　[splitting-compactness 第 31 行](novelty_matrix.md#L31)
- **核验记录**　证明见所列原文。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t435"></a>

## T435 固定波包的远距分裂公式

固定 f,g∈F¹（复振幅计入），L 沿固定实方向趋∞，f_L=D_L f+D_−L g。若极限分母正，lim R=[N(f)+N(g)+2q₀||W(f,g)||₁]/[D(f)+D(g)+2A(f)A(g)]，q₀=2/π。固定有限多个分量且所有自中心与无序中点两两分离时，对自项和无序交叉项求和。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　Wigner 三包络 L¹ 分离；相位乘积可积时 Riemann–Lebesgue，以 |cos| Fourier 系列得到 q₀；双色振幅 overlap 消失。宽度固定，不能让位移与改变形状同时取极限。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　固定有限数量、形状与权重，L→∞。
- **原创性初判**　形状任意的分裂公式。
- **物理意义**　分离波包的全平面交叉 Wigner 范数控制其远距效率。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T103](#t103)、[T412](#t412)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 201–211 行](frozen_sources/escape_variation.tex#L201-L211) · [reserve.md 第 360–369 行](audit_parts/reserve.md#L360-L369)
- **原创性矩阵**　[splitting-compactness 第 31 行](novelty_matrix.md#L31)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t436"></a>

## T436 分裂的同型、相干束及阈值判据

其中一束相干时 ||W(f,g)||₁=A(f)A(g)。同型时交叉比 q₀ W/B，与原 R 加权平均；R>q₀ 时严格下降、R≤q₀ 时极限≤q₀。若两个自项已满足 W≤B，G_i=B_i−W_i，J=q₀||W(f,g)||₁−A(f)A(g)，调正相对幅度可跨 1 当且仅当 J>√(G_fG_g)。固定比例相干分裂或同形分裂不实现 M>R₁>q₀。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T435。两平权相干束分裂无法 Weyl 紧化却 R→q₀；先分离再令一束幅 t↓0 可选对角而强趋真空且 R→q₀，不能在 D=0 连续延拓 R。多束固定相干猫态，B→A_s², W→S+q₀(A_s²−S), m→S，R→q₀。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　固定形状先分离，再可选 t↓0 的对角序列。
- **原创性初判**　分裂约束及真实质量分裂/缺陷退化例。
- **物理意义**　定量说明同型或含相干包的分裂何时能提高原比值或越过系数 1。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T435](#t435)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 210–213 行](frozen_sources/escape_variation.tex#L210-L213) · [midpoint.tex 第 238 行](frozen_sources/midpoint.tex#L238) · [reserve.md 第 370–379 行](audit_parts/reserve.md#L370-L379)
- **原创性矩阵**　[splitting-compactness 第 31 行](novelty_matrix.md#L31)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t437"></a>

## T437 假定极大态存在的驻点与 Wigner 零集

若 f 实现 M 且 D>0，则对任意 h∈F¹ 和任意实 σ、|σ|≤1、σ=sgn W_f 于非零处，Re∫σW(h,f)=M A(f) Re∫h f̄/|f| dγ +(1−M)Re⟨f,h⟩。因而 W_f≠0 几乎处处。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　用支持函数最大化可微二次型，选 h,ih 与可数 Fock 基；f 整函数零点可忽略，W_f 的零集若正测度会给同一非零宇称向量被全基正交。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　条件必要，与存在性分开。
- **物理意义**　为假定存在的最佳纯态给出可检验的驻点方程与零集约束。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T103](#t103)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 215–220 行](frozen_sources/escape_variation.tex#L215-L220) · [reserve.md 第 380–389 行](audit_parts/reserve.md#L380-L389)
- **原创性矩阵**　[splitting-compactness 第 31 行](novelty_matrix.md#L31)
- **核验记录**　证明见所列原文。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t438"></a>

## T438 强收敛的多尺度严格上升与光子矩

任固定非常数 P₀、足够小 δ，可依次将 T431 用于完整前缀，取 n_j 严格递增及 a_j=A(g_j)<δ2^(−j)，得 R(P_j) 严格上升，P_j→f∈F¹、R(f)>R(P₀)，f 无限 Fock 支撑；可使所有有限阶光子矩有限。设 a=Σa_j≤A₀=A(P₀)，W(f)−B(f)≤W₀−B₀+6A₀a+a²。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　绝对可和控制所有对角 2Σa_j²、交叉 4Σ_{i<j}a_i a_j、基态交叉 4A₀a。P₀=z、a≤1/64 时 gap G>0.02693 且所有中间态及极限 R<0.98328（是上界）。预算一：n≥64、n≥4d log(2n) 给 a_j≤e^(−n/4)。预算二：从 768^(−256)z^513 出发，递增奇数，以前一首系数为基，|λ_j/λ_(j−1)|=(3n_j/2)^((n_(j−1)−n_j)/2)，则 a_j/a_(j−1)≤(2/3)^((n_j−n_(j−1))/2)，总尾≤3a_513<1/64。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　各前缀有限，极限支撑无限。
- **极限次序**　每步 n_j 按完整前缀重选，之后 j→∞。
- **原创性初判**　多尺度严格构造、无统一跨步收敛率或系数一突破。
- **物理意义**　多尺度远环可在所有固定光子矩有限的无限支撑纯态中提高比值。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T103](#t103)、[T431](#t431)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 223–242 行](frozen_sources/escape_variation.tex#L223-L242) · [reserve.md 第 390–399 行](audit_parts/reserve.md#L390-L399)
- **原创性矩阵**　[escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_check.py](frozen_sources/escape_check.py) · [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_check.txt](verification_logs/reserve_audit/escape_check.txt) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t439"></a>

## T439 中点缺陷的精确恒等与负部等价

设 M,D_gauss 独立 CN(1)，Z∼CN(2)。E_D[P(m+D)P(m−D)]=P(m)^2，E T_P(Z)=E|P(M)|²；于是 G_P(m)=E_D|P(m+D)P(m−D)|−|P(m)|²≥0，D(P)=E_M G_P(M)，原命题精确等价 2E(−T_P)_+≤E_M G_P(M)。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　复密度 CN(v) 为 e^(−|z|²/v)/(πv)；中点角均值；Wigner 高斯生成核。任复多项式，不依归一化。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　精确保留中点相关性。
- **物理意义**　以非负的 Wigner 中点余量重写全平面的半阶比较。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[midpoint.tex 第 17–40 行](frozen_sources/midpoint.tex#L17-L40) · [reserve.md 第 400–409 行](audit_parts/reserve.md#L400-L409)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t440"></a>

## T440 逐中点比较被二次式反驳

P=z² 给 G=2，T=|z|⁴−4|z|²+2。把左端换成 M 密度后为 4e^(−|m|²)(−T_P(2m))_+。当 |m|²=1/2 值为 8e^(−1/2)>2，邻近开环带亦失败；全积分对此态仍满足猜想。

总表 `REJECTED`，分册 `REJECTED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　在中点而非积分层面失败，T439；二次穷举无关。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　已证分析策略障碍。
- **物理意义**　明确排除逐中点版上界，原积分比较仍然可成立。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T439](#t439)
- **相关条目**　无
- **来源**　[midpoint.tex 第 42–45 行](frozen_sources/midpoint.tex#L42-L45) · [reserve.md 第 410–419 行](audit_parts/reserve.md#L410-L419)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　反例或明确限制见原文。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t441"></a>

## T441 平方多项式及重根族的精确缺陷系数

P=H²，H(m+t)H(m−t)=Σ_j q_(2j)(m)t^(2j)，则 G=Σ_{j≥1}(2j)!|q_(2j)|²。特别 n=2m、P=(z−a)^n、λ=|a|²/2，T=n!L_n(|z−a|²)，D/n!=Σ_{j=1}^m w_j L_(n−2j)(−2λ)，w_j=binom(m,j)²/binom(n,2j)。设 h_(n,k)=∫₀∞ e^(−y)y^k/k!(−L_n(2y))_+dy，A_(n,k)=Σ w_j Σ_{l≤min(k,n−2j)}2^l binom(n−2j,l)binom(k,l)。e^λN/n!、e^λD/n! 的 λ^k/k! 系数是 2h 和 A。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　整偶次平方，无奇重根，后者只下界见 T424；复 Gaussian 正交和非中心指数—泊松混合；A_(n,k)>0 且随 k 不减。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　精确系数产生连续 a 的证书。
- **物理意义**　平方与重根族的 Husimi 缺陷可逐个系数计算。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T439](#t439)
- **相关条目**　无
- **来源**　[midpoint.tex 第 48–81 行](frozen_sources/midpoint.tex#L48-L81) · [reserve.md 第 420–429 行](audit_parts/reserve.md#L420-L429)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t442"></a>

## T442 原始偶次证书及任意偶次数的大位移

对 n=2,4,…,40 及全复 a 严格 W<B；有限 853 个主要系数 2h/A<0.73，之后的无穷尾严格小于 1。任偶 n≥2 如 |a|>2√n+√(4n+2log2) 则严格 W<B，即使超出有限证书。二次重根也有手工证，k=0 负部期望 .72898926…，k≥1 至多 4√2/(3e)<1。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　根隔离与单位位移矩阵元 |e^(−y)L_n(2y)|≤1；阈值尾界 2(2n)^(k+1)/(k+1)!；Jacobi 根界与 Gaussian 尾给大位移。T426 后续扩大范围。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　原证书最高 40；大位移分支无统一 cutoff。
- **极限次序**　固定次数，所有根位置和无穷 k；大位移独立适用所有偶次。
- **原创性初判**　偶次连续 a 的早期严格全覆盖及通用大位移补充分区。
- **物理意义**　对给定有限偶次数和普适大位移支路给出连续参数的严格比较。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T441](#t441)
- **相关条目**　[T426](#t426)
- **来源**　[midpoint.tex 第 57–108 行](frozen_sources/midpoint.tex#L57-L108) · [midpoint_certificate.py 第 20–174 行](frozen_sources/midpoint_certificate.py#L20-L174) · [reserve.md 第 430–439 行](audit_parts/reserve.md#L430-L439)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 本轮默认模式通过，853 条有限系数及 20 个尾段。 [midpoint_certificate.py](frozen_sources/midpoint_certificate.py) · [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint_original.txt](verification_logs/reserve_audit/midpoint_original.txt) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t443"></a>

## T443 偶数重根大次数的位移一致常数

lim_{n→∞, n偶} sup_a R((z−a)^n)=C₀=8Γ(3/4)²/π^(5/2)。固定 k，b_(n,k)=2h/A→C_k=4 Beta(k+3/4,3/4)/(π²c_k)，C₀=C₁，其后严格下降；a=0 给匹配下界。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T441、T444，Beta–binomial 反正弦权、固定 k 的文献 Laguerre 渐近；任何根位的 R 是 b 的正权平均。无有效起点，T425 覆盖奇偶。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　偶 n 无界。
- **极限次序**　先 sup_a，再令偶 n→∞。
- **原创性初判**　位移一致的奇偶早期版本。
- **物理意义**　量化高偶次数重根族在所有位移参数上最强的半阶缺陷效率。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T441](#t441)、[T444](#t444)
- **相关条目**　无
- **外部或标准输入**　Aptekarev–Tulyakov 的固定指标 Laguerre Lᵖ 渐近；随阶增长的指标由 T444 控制。
- **来源**　[midpoint.tex 第 135–187 行](frozen_sources/midpoint.tex#L135-L187) · [reserve.md 第 440–449 行](audit_parts/reserve.md#L440-L449)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t444"></a>

## T444 Laguerre 增长指标的统一端点控制

A_(n,k)≳(2n)^k/k!√[n/(k+1)]（1≤k≤6n）。μ_n(dt)=4n e^(−4nt)L_n(4nt)²dt 弱收敛到 [0,1] 反正弦分布；两段 Cauchy–Schwarz 给 2h≤[(2n)^k/k!][2√n/√(2k+1)] ((1−δ)^(k+1/2)+√μ_n([1−δ,1]))。由此 k(n)→∞ 时 b→0（k≤6n），k≥6n 用阶乘尾（偶次 b≤2(e/3)^(k+1)）。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　Jacobi 固定长度路径矩、紧支撑矩确定性；c_j≥c/√(j+1)。先 n→∞ 再 δ↓0；奇次常数差异见 T424/425，仍有统一正下界。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　Laguerre 指标 n、泊松指标 k 可无界。
- **极限次序**　对增长 k 先 n→∞，再 δ↓0；k≥6n 独立估计。
- **原创性初判**　关键排除随次数发散系数，不能由固定 k 渐近替代。
- **物理意义**　控制同时增长的 Laguerre 指标，避免只证明固定系数时漏掉整体最坏方向。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T424](#t424)、[T441](#t441)
- **相关条目**　无
- **来源**　[midpoint.tex 第 147–187 行](frozen_sources/midpoint.tex#L147-L187) · [photon_variation.tex 第 192–193 行](frozen_sources/photon_variation.tex#L192-L193) · [reserve.md 第 450–459 行](audit_parts/reserve.md#L450-L459)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t445"></a>

## T445 一次多项式比值的最大者

对 b≠0、a∈ℂ，R(b(z−a))≤R₁=(4e^(−1/2)−2)/(π/2−1)=0.7465406115…，等号恰 a=0；T405 给 j≥1 的系数 B_j/D_j<4/[2^j j!(j+2)]≤2/3<R₁，j=0 恰 R₁。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　纯单模，一次 Bargmann 多项式和其整体缩放；莱斯系数正权平均。与全空间最大假设和压缩酉轨道是不同集合。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　最高 n=1。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　比之前严格 W<B 更强的类内极值。
- **物理意义**　确定真空—单光子纯态平面上的最优增量效率。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T405](#t405)
- **相关条目**　无
- **来源**　[midpoint.tex 第 190–208 行](frozen_sources/midpoint.tex#L190-L208) · [reserve.md 第 460–469 行](audit_parts/reserve.md#L460-L469)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [verify.wl](frozen_sources/verify.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt) · [verify.txt](verification_logs/reserve_audit/verify.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t446"></a>

## T446 Gaussian 单光子轨道上压缩严格降低比值

对单光子作 Weyl 位移、旋转和实压缩 r（τ=tanh r），W 不变；B_r=(π/2)cosh r[Eθ√(1+τcos2θ)]²≥(π/4)(1+cosh r)，故 r≠0 时 R<R₁，r=0 取等。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　压缩单光子 Bargmann 函数 (1−τ²)^(3/4)z e^(τz²/2)，几何角平均；纯态，无截止。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　独立的 Gaussian 酉轨道极值。
- **物理意义**　单光子轨道的压缩增加 Husimi 幅度代价而保持 Wigner 负体积。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[midpoint.tex 第 195 行](frozen_sources/midpoint.tex#L195) · [midpoint.tex 第 210–216 行](frozen_sources/midpoint.tex#L210-L216) · [reserve.md 第 470–479 行](audit_parts/reserve.md#L470-L479)
- **原创性矩阵**　[photon-family 第 24 行](novelty_matrix.md#L24)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t447"></a>

## T447 任意偶二次多项式的严格比较

对 A+Bz²，非零 B 时 W<B，常数态取等。归约 P=z²−b，b≥0。b∈[0,14] 的 896 组参数闭区间给首一多项式 B−W>0.385；b≥14 解析比较：B−b²−2≥2−32e^(−7)>80e^(−4)≥2J，J=E[4u−2−(u−b)²−2bu(1−cosθ)]_+。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　u∼Exp(mean 2)；角均值下界 L+l²/(4L)，L=max(u,b),l=min；有限盒宽 1/64，角 64 格，向外舍入；仅偶二次，不含线性和二次同时存在的一般情形。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　最高 n=2。
- **极限次序**　完整 b≥0 的二段证据，无极限。
- **原创性初判**　零点互异的完整子类结果。
- **物理意义**　给任意偶二次 Bargmann 纯态连续系数域的严格半阶比较。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[midpoint.tex 第 111–127 行](frozen_sources/midpoint.tex#L111-L127) · [midpoint_quadratic.py 第 12–68 行](frozen_sources/midpoint_quadratic.py#L12-L68) · [reserve.md 第 480–489 行](audit_parts/reserve.md#L480-L489)
- **原创性矩阵**　[midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 本轮有理区间证书通过全部 896 个区间，加性严格余量>0.385。 [midpoint_quadratic.py](frozen_sources/midpoint_quadratic.py) · [midpoint.wl](frozen_sources/midpoint.wl) · [midpoint_quadratic.txt](verification_logs/reserve_audit/midpoint_quadratic.txt) · [midpoint.txt](verification_logs/reserve_audit/midpoint.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t448"></a>

## T448 多边形零点的平方族数值试探

对 P=(b+z^d/√(2^d d!))²、d=1,…,16、每个 61 个 b 的试网格，取角积分解析及径向数值积分；细网格最大 R≈.7294，无数值严格违反。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　离散参数、径向求积误差是诊断，无全类严谨界。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　最高多项式次数 32。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　未证的多零点扩张。
- **物理意义**　对多边形零点平方族的有限网格筛选，仅产生数值候选。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[midpoint.tex 第 129–130 行](frozen_sources/midpoint.tex#L129-L130) · [midpoint_polygon.py 第 12–71 行](frozen_sources/midpoint_polygon.py#L12-L71) · [reserve.md 第 490–499 行](audit_parts/reserve.md#L490-L499)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 本轮复跑粗/细网格最大 .7294276684/.7293569451；粗最大位于 d=1,b≈.03585，细最大在 d=1,b=0。该点独立自适应求积 .72898926，网格最大会偏高。 [midpoint_polygon.txt](verification_logs/reserve_audit/midpoint_polygon.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t449"></a>

## T449 STFT 约定及连续 Gaussian 窗口搜索等价

g_{u,v}(x)=(u/π)^(1/4)e^(−(u+iv)x²/2)，以 dq dp/(2π) 的窗变换 V_gf，固定归一化 f 上 sqrt(B)=||V_gf||₁/2，W=||V_(Πf)f||₁/2；改变 u>0,v∈ℝ 表示单模压缩方向和强度（位移和最终旋转可略）。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　W 依辛变换不变；固定波函数上优化分母，无重投影；FFT 代码是这两个连续恒等式的采样近似。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　比较 W 和 B 的 STFT 规范，无需正缺陷阈值。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　数值归一化与方法。
- **物理意义**　用 STFT 改变高斯窗口来计算同一物理态的压缩 Husimi 泛函。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[midpoint.tex 第 219–224 行](frozen_sources/midpoint.tex#L219-L224) · [squeeze_orbits.py 第 24–38 行](frozen_sources/squeeze_orbits.py#L24-L38) · [half_order_search.py 第 29–42 行](frozen_sources/half_order_search.py#L29-L42) · [reserve.md 第 500–509 行](audit_parts/reserve.md#L500-L509)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　证明见所列原文。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t450"></a>

## T450 Gaussian 窗口搜索的 32 个固定种子

18 个不对称复多项式种子（3,5,7）、6 猫态、4 个完整三次相位波函数及对应 4 个 n≤15 投影，|log u|≤2,|v|≤4。代表圆窗→优化 R：奇猫 .7262→.7451，γ=.5 填充 .4397→.6356，γ=.85 .3940→.6595，γ=.85 投影 .4407→.6072。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　源脚本默认复算 .080；笔记称部分另用 .025 加细，仓内没有这些网格输出。仅有限种子和有界窗口。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　含 n≤15 的投影，另含完整波函数。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　数值诊断窗形可能重要。
- **物理意义**　比较固定态在圆形与压缩高斯窗口下的有限搜索结果。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T449](#t449)
- **相关条目**　无
- **来源**　[midpoint.tex 第 226–235 行](frozen_sources/midpoint.tex#L226-L235) · [squeeze_orbits.py 第 41–50 行](frozen_sources/squeeze_orbits.py#L41-L50) · [squeeze_orbits.py 第 78–92 行](frozen_sources/squeeze_orbits.py#L78-L92) · [reserve.md 第 510–519 行](audit_parts/reserve.md#L510-L519)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 历史数值；未重新优化全部 32 种。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t451"></a>

## T451 联合系数及压缩搜索的 36 个端点和假阳性

3,5,7 次各 12 起点，优化复系数和 |r|≤1.4；粗网格最高 .75042，独立 STFT 复算三组实际最好约 .74639,.74633,.74622，均低于 R₁。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　保存的 npz 可复算 .060，组最佳再用 .030。粗扫描用 float32 及分母护栏；.75042 属分辨率假阳性，且即便跨 R₁ 也不会即刻跨 1。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　初态多项式最高 3,5,7；压缩后不再截止。
- **极限次序**　复算固定端点；先 .060，后 .030 精化，不是数学极限。
- **原创性初判**　搜索失败排查，不能推断全局最大。
- **物理意义**　通过精化网格检验联合态系数及压缩搜索的浮点候选。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T449](#t449)
- **相关条目**　无
- **来源**　[midpoint.tex 第 236 行](frozen_sources/midpoint.tex#L236) · [squeeze_seeds.py 第 12–77 行](frozen_sources/squeeze_seeds.py#L12-L77) · [squeeze_orbits.py 第 53–74 行](frozen_sources/squeeze_orbits.py#L53-L74) · [squeeze_endpoints.npz](frozen_sources/squeeze_endpoints.npz) · [reserve.md 第 520–529 行](audit_parts/reserve.md#L520-L529)
- **原创性矩阵**　[finite-and-numeric 第 33 行](novelty_matrix.md#L33)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 本轮组最好 .060/.030 值为 (0.7463902786,0.7463927719)、(0.7463296744,0.7463277691)、(0.7462239572,0.7462207048)。 [squeeze_endpoint_recheck.txt](verification_logs/reserve_audit/squeeze_endpoint_recheck.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t452"></a>

## T452 非共振高次扰动的精确分子分母首项

固定 P 的次数 d≥0、首项模 v>0、1<s<2，U=sn，g=U^((d−n)/2)e^(iφ)z^n，k=(1−1/s)^d，M_s^ang=Γ((s+1)/2)/(√πΓ(1+s/2))。ΔN/(U^d e^(−U/2))→HN=v²(2k/v)^s M_s^ang/(s−1)，ΔA/(U^(d/2)e^(−U/2))→HA=v^(1−s)Γ(1−s/2)Γ((s−1)/2)/[2sΓ(s/2)Γ((3−s)/2)]，ΔD 同分母 →2A(P)HA。相位一致。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　固定 P,s，n→∞；环带 h=u−U 的主部及指数尾，经阈值 Mellin；径向两次分部积分将 ∫[E|1+re^(iθ)|−1]r^(−s−1)dr 化成 (2πs²)⁻¹∫ℝ² |y|^(−s)|e₁+y|^(−1)d²y，Gamma 高斯卷积。s=1 共振项消失；s=2 属不同尾秩。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　n 无界，新扰动每一项仍有限。
- **极限次序**　固定 P 和 1<s<2，再 n→∞，相位一致。
- **原创性初判**　对全相空间积分给精确渐近等号，强于单环带下界。
- **物理意义**　量化弱高次环带的 Wigner 增益和 Husimi 代价在非共振尺度上的首项。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T411](#t411)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 276–321 行](frozen_sources/escape_variation.tex#L276-L321) · [reserve.md 第 530–539 行](audit_parts/reserve.md#L530-L539)
- **原创性矩阵**　[escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t453"></a>

## T453 真空方向退化的连续极限比

若 P 非零常数，T452 的比值给 lim_{n→∞}R(P+g)=V(s)=2^sΓ((3−s)/2)/(√πΓ(1−s/2))。V 在 1<s<2 严格递减，s↓1→2/π、s↑2→0，值域 (0,2/π)。s=3/2 独立有理证书 [0.53926,0.53943]。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　每个 s 先固定；P+g 强趋同一相干态，D→0；不能将 s 同时推向端点。积分展开用二项平方与 r↔1/r，自 J=80 截断尾≤1/(4J²)。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　n 无界且各态有限。
- **极限次序**　固定 s 再 n→∞；V(s) 的端点另按 s 的一侧极限。
- **原创性初判**　缺陷比无连续相干延拓的一族严格例。
- **物理意义**　给出相干真空两能级构造随环带尺度变化的连续极限效率。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T452](#t452)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 323–339 行](frozen_sources/escape_variation.tex#L323-L339) · [escape_check.py 第 59–73 行](frozen_sources/escape_check.py#L59-L73) · [reserve.md 第 540–549 行](audit_parts/reserve.md#L540-L549)
- **原创性矩阵**　[escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_check.py](frozen_sources/escape_check.py) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt) · [escape_check.txt](verification_logs/reserve_audit/escape_check.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t454"></a>

## T454 远距任意形状纯高斯束的锐缺陷上界

固定有限个单模纯 Gaussian 波包 g_i（含固定复权），至少两个非零。中心最小两两分离→∞ 时，limsup R(Σ D_{a_i(L)}g_i)≤C_G=8Γ(3/4)²/π^(5/2)=.6867250604…<.69<R₁；C_G 为所有这类极限之上确界。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　相同干涉中点允许，上界用每对三角不等式；锐性取 x_j=1/m、η_j=r e^(2πij/m)、中心 L3^j，先固定 m,r 令 L→∞，再 r↑1，最后 m→∞，可取可归一化对角序列。宽度固定，强重叠或异形非高斯未覆盖。 上界允许不同交叉对有相同中点；仅锐性构造选用所有无序对中点互异。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　上界固定 m 和形状再分离；锐性严格按 L→∞、r↑1、m→∞。
- **原创性初判**　比逐对粗估 2√2/π 更强的锐分裂界；数值同高阶 Fock 常数。
- **物理意义**　给多束分离任意纯高斯形状的一类锐逃逸界。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T435](#t435)、[T455](#t455)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 342–397 行](frozen_sources/escape_variation.tex#L342-L397) · [reserve.md 第 550–559 行](audit_parts/reserve.md#L550-L559)
- **原创性矩阵**　[gaussian-splitting 第 32 行](novelty_matrix.md#L32)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_check.py](frozen_sources/escape_check.py) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt) · [escape_check.txt](verification_logs/reserve_audit/escape_check.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t455"></a>

## T455 压缩态核、圆周能量与对角补偿

固定高斯圆盘参数 η、ζ，K(η,ζ)=|1−η̄ζ|^(1/2)，x_i=A(g_i)；m_i=x_i²K(η_i,η_i)、||W(g_i,g_j)||₁=x_ix_jK(η_i,η_j)。令 H 是圆周 |u−v|^(1/2) 关于 Poisson 测度的双延拓，则 K≤H，任意圆周概率 ν 能量≤c_○=√2Γ(3/4)/(√πΓ(5/4))，且 H(z,z)≥c_○K(z,z)。故 off-diagonal Σ x_ix_j K≤c_○[(Σx_i)²−Σm_i]。

总表 `SOURCE_PROVED`，分册 `SOURCE_PROVED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　Gaussian 同变换、Bargmann 重叠；圆周能量来自 e^(−t|u−v|²) 的非负 Fourier 系数；对角由 Möbius 变换和单调积分比较。C_G=(2/π)c_○。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　定值核比较，无截断。
- **原创性初判**　锐常数机制，补偿实际物理质量。
- **物理意义**　将分离压缩束的交叉 Wigner 范数约化为圆盘及圆周核能量。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　无
- **来源**　[escape_variation.tex 第 350–395 行](frozen_sources/escape_variation.tex#L350-L395) · [reserve.md 第 560–569 行](audit_parts/reserve.md#L560-L569)
- **原创性矩阵**　[gaussian-splitting 第 32 行](novelty_matrix.md#L32)
- **核验记录**　证明见原文；配套符号/数值组件已复跑。 [escape_variation.wl](frozen_sources/escape_variation.wl) · [escape_check.py](frozen_sources/escape_check.py) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt) · [escape_check.txt](verification_logs/reserve_audit/escape_check.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t456"></a>

## T456 单光子是全态最大者的候选

候选 R(f)≤R₁ 对全部单模纯态失败。T418 是有限明确反例；T427、T428 固定物理方向上升；T431 再排除任意非恒定有限 Fock 支撑。T445–T446 的比值极大仅在两个指定类成立。

总表 `REJECTED`，分册 `REJECTED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　混态上确界不能比纯态高（T433），故同样不能修复候选。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　可靠的失效边界。
- **物理意义**　有限严格见证排除单光子作为全空间最佳态，保留指定子类的最优性。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T418](#t418)、[T427](#t427)、[T428](#t428)、[T431](#t431)、[T445](#t445)、[T446](#t446)
- **相关条目**　[T433](#t433)
- **来源**　[photon_variation.tex 第 40–99 行](frozen_sources/photon_variation.tex#L40-L99) · [escape_variation.tex 第 19–46 行](frozen_sources/escape_variation.tex#L19-L46) · [escape_variation.tex 第 89–104 行](frozen_sources/escape_variation.tex#L89-L104) · [midpoint.tex 第 190–236 行](frozen_sources/midpoint.tex#L190-L236) · [reserve.md 第 570–579 行](audit_parts/reserve.md#L570-L579)
- **原创性矩阵**　[photon-variation 第 28 行](novelty_matrix.md#L28) · [escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　反例或明确限制见原文。 [photon_variation.wl](frozen_sources/photon_variation.wl) · [escape_variation.wl](frozen_sources/escape_variation.wl) · [photon_variation.txt](verification_logs/reserve_audit/photon_variation.txt) · [escape_variation.txt](verification_logs/reserve_audit/escape_variation.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t457"></a>

## T457 逃逸和极值路线尚未完成的边界

开放：一般异形非高斯分裂与强重叠多尺度的锐控制、最优 F¹ 序列在位移下的紧化、全空间极值是否取到、平方子类最优值，以及重根次数 64 至未显式 n₀ 的全位移桥。在后来已核验的 T116 中，固定模数纯态极大化序列的 liminf D>0 已解决；剩余条件是紧化。

总表 `CONJECTURE`，分册 `CONJECTURE`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T413 cutoff 常数和 T431 多步常数均允许依参数，无统一极限；从单步上升直接相加不足。真空和压缩的端点见 T428、T453。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　明确开放边界，不当作完成结论。
- **物理意义**　定位全局取到性与异形分裂仍缺的步骤。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T116](#t116)、[T413](#t413)、[T425](#t425)、[T426](#t426)、[T431](#t431)、[T434](#t434)、[T436](#t436)、[T454](#t454)
- **来源**　[escape_variation.tex 第 194–220 行](frozen_sources/escape_variation.tex#L194-L220) · [escape_variation.tex 第 263–273 行](frozen_sources/escape_variation.tex#L263-L273) · [escape_variation.tex 第 347–348 行](frozen_sources/escape_variation.tex#L347-L348) · [escape_variation.tex 第 397 行](frozen_sources/escape_variation.tex#L397) · [photon_variation.tex 第 124 行](frozen_sources/photon_variation.tex#L124) · [photon_variation.tex 第 152 行](frozen_sources/photon_variation.tex#L152) · [photon_variation.tex 第 200 行](frozen_sources/photon_variation.tex#L200) · [reserve.md 第 580–589 行](audit_parts/reserve.md#L580-L589)
- **原创性矩阵**　[splitting-compactness 第 31 行](novelty_matrix.md#L31) · [gaussian-splitting 第 32 行](novelty_matrix.md#L32) · [midpoint 第 27 行](novelty_matrix.md#L27)
- **核验记录**　档案未证。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t458"></a>

## T458 相干统一定理配套证书及临界值诊断

有理数外包 0.63661977<2/π<0.63661978、0.74654<R₁<0.74655、差>0.1099，Green 前因子 <237，奇调和平方和余项的严格夹逼包含 π²/8。

总表 `CHECKED`，分册 `CHECKED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　仅为有理数检查；临界值的独立浮点对照另见 T460。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　标量辅助证书。
- **模数**　1
- **缺陷**　标量区间和系数证书，无新的态或缺陷阈值。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　伴随审计证据。
- **物理意义**　精确区间认证单光子值相对纯态相干边界的间隙。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T117](#t117)、[T460](#t460)
- **来源**　[coherent_uniform_check.py 第 6–75 行](frozen_sources/coherent_uniform_check.py#L6-L75) · [reserve.md 第 590–599 行](audit_parts/reserve.md#L590-L599)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　本轮所列程序重跑通过；全称证明所需解析桥见原文。 本轮有理断言通过。 [coherent_uniform_check.py](frozen_sources/coherent_uniform_check.py) · [coherent_uniform_check.txt](verification_logs/reserve_audit/coherent_uniform_check.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t459"></a>

## T459 逃逸机制的失败变体

用 |ΔA|≤A(g) 无法分辨增益；仅对相位平均不能保证指定相位；U=n 固定宽环的 (1−n/u)^d 主项消失；固定盘二阶导漏逃逸主项；先把 cos 在正部中取均值会改系数；仅 Hilbert 有界不能推出 F¹ 紧性；逐对 ||W(f,g)||₁≤A(f)A(g) 对异压缩已失败。

总表 `REJECTED`，分册 `REJECTED`。 保留分册级别；所列证据按其有限范围解读。

- **假设**　T410、T428、T431、T434–T436、T452。标记为不成立的推广或不足的策略，各自仍有其限定可用范围。
- **空间**　单模 Bargmann–Fock 空间、复多项式或所指的平面辅助核。
- **归一化**　Z=X+iY（X,Y 独立 N(0,1)），A=E|f(Z)|，B=A²，m=∫|f|²e^(−|z|²)d²z/π；对归一化态 m=1，未归一化按范数平方齐次。
- **纯态或混态**　单模纯态或其辅助数学对象；特殊族以陈述为准。
- **模数**　1
- **缺陷**　N=W−m，D=B−m；如取 R=N/D 必须 D>0。只作 W−B 比较时不需要取商。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　方便综述追踪失败路线和修正。
- **物理意义**　记录已经排除的强推论，防止把局部或单支路结论用作全局猜想。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　[T410](#t410)、[T428](#t428)、[T431](#t431)、[T434](#t434)、[T436](#t436)、[T452](#t452)
- **相关条目**　无
- **来源**　[escape_variation.tex 第 263–271 行](frozen_sources/escape_variation.tex#L263-L271) · [reserve.md 第 600–609 行](audit_parts/reserve.md#L600-L609)
- **原创性矩阵**　[escape-variation 第 29 行](novelty_matrix.md#L29)
- **核验记录**　反例或明确限制见原文。
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)

<a id="t460"></a>

## T460 相干统一定理的临界值坐标对照

同一临界值以物理坐标与逆映射坐标各作浮点求积，结果 25.218471003 与 25.218471002，差 4.9×10^(−10)。

总表 `NUMERIC_ONLY`，分册 `NUMERIC_ONLY`。 有限数值实验或求积的复跑。无全称解析证明。

- **假设**　数值诊断，未主张临界系数的数学误差边界；对应 coherent_uniform.tex 主审查。
- **空间**　单模光学波函数／Hilbert 密度算符；适用细节见假设。
- **归一化**　单模 ℏ=1、[x,p]=i，α=(x+ip)/√2，Q=⟨α|ρ|α⟩/(2π)，∫W=∫Q=1（归一化态），W=∫|W|，B=(∫√Q)^2/(8π)。
- **纯态或混态**　固定多项式的数值辅助对象。
- **模数**　1
- **缺陷**　固定切片积分的数值对照，无态空间缺陷极限。
- **光子截断**　无预设统一 cutoff；所指对象的具体次数或空间见命题与假设。
- **极限次序**　无额外取极限次序，或已在陈述与假设给出。
- **原创性初判**　伴随诊断。
- **物理意义**　用固定临界值的两种坐标求积作数值诊断。
- **范围备注**　适用范围以陈述和来源所列条件为准。
- **本地证明依赖**　无
- **相关条目**　[T105](#t105)、[T118](#t118)
- **来源**　[coherent_uniform_check.py 第 34–75 行](frozen_sources/coherent_uniform_check.py#L34-L75) · [reserve.md 第 610–618 行](audit_parts/reserve.md#L610-L618)
- **原创性矩阵**　[I 第 12 行](novelty_matrix.md#L12)
- **核验记录**　浮点搜索或求积，仅作为数值证据。 本轮复现 4.9e−10 浮点差。 [coherent_uniform_check.py](frozen_sources/coherent_uniform_check.py) · [coherent_uniform_check.txt](verification_logs/reserve_audit/coherent_uniform_check.txt)
- **原始分册**　[registry_reserve.json](audit_parts/registry_reserve.json)
