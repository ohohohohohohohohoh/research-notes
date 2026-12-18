# 定理依赖图

本文件保留此前审计记录。2026 年 12 月 3 日终轮的无损混态锐系数、猫态损耗证明、条件制备推论、文献判读及待签事项见[最终修改报告](FINAL_REVISION_REPORT.md)和[作者确认清单](AUTHOR_CONFIRMATION.md)。


有向边 `前置条目 → 推出命题` 表示实际证明依赖。对照例、数值复跑、历史归属和开放问题的背景列在总表的相关条目中。

## 主链

```mermaid
flowchart LR
  T101["T101 Wehrl 稳定性"]
  T102["T102 中心化紧性"]
  T103["T103 Wigner 尾"]
  T105["T105 值平面投影"]
  T106["T106 Green 比较"]
  T107["T107 内区能量"]
  T108["T108 单模锐界"]
  T109["T109 Gamma 切片"]
  T110["T110 多模圆平均"]
  T111["T111 无损锐上界"]
  T112["T112 分离锐例"]
  T114["T114 固定模数锐值"]
  T202["T202 纯损耗核"]
  T204["T204 一致线性化"]
  T206["T206 密度衰减权"]
  T207["T207 固定损耗输入效率"]
  T208["T208 交叉上界"]
  T209["T209 递增偶数态"]
  T210["T210 输入交叉函数"]
  T212["T212 Gamma 尾"]
  T213["T213 截断小于斜率一"]
  T214["T214 中间斜率下界"]
  T215["T215 截断至少斜率二"]
  T216["T216 输出纯化"]
  T217["T217 向量尾"]
  T218["T218 固定损耗指数"]
  T219["T219 固定损耗输出效率"]
  T220["T220 半透射恒等式"]
  T101 --> T102
  T101 --> T103
  T102 --> T103
  T105 --> T106
  T109 --> T107
  T101 --> T108
  T102 --> T108
  T103 --> T108
  T106 --> T108
  T107 --> T108
  T112 --> T108
  T106 --> T110
  T109 --> T110
  T101 --> T111
  T102 --> T111
  T103 --> T111
  T107 --> T111
  T110 --> T111
  T111 --> T114
  T112 --> T114
  T103 --> T204
  T202 --> T204
  T204 --> T207
  T206 --> T207
  T108 --> T208
  T204 --> T208
  T206 --> T208
  T103 --> T209
  T202 --> T209
  T208 --> T210
  T209 --> T210
  T204 --> T213
  T212 --> T213
  T103 --> T214
  T108 --> T215
  T214 --> T215
  T202 --> T216
  T102 --> T217
  T103 --> T217
  T216 --> T217
  T217 --> T218
  T216 --> T219
  T217 --> T219
  T218 --> T219
  T220 --> T219
  T202 --> T220
```

## 完整依赖邻接表

| 条目 | 证明依赖 |
| --- | --- |
| [T101](theorem_registry.md#t101) Quantitative Wehrl stability and centering | — |
| [T102](theorem_registry.md#t102) Centered amplitude control and compact directions | [T101](theorem_registry.md#t101) |
| [T103](theorem_registry.md#t103) Parity, Wigner tails and linearization | [T101](theorem_registry.md#t101)、[T102](theorem_registry.md#t102) |
| [T104](theorem_registry.md#t104) Single-mode Jensen kernel and fast radial comparison | — |
| [T105](theorem_registry.md#t105) Value plane coarea and circle identity | — |
| [T106](theorem_registry.md#t106) Uniform value-plane Green estimate | [T105](theorem_registry.md#t105) |
| [T107](theorem_registry.md#t107) Finite-radius energy absorbs the Fock diagonal | [T104](theorem_registry.md#t104)、[T109](theorem_registry.md#t109) |
| [T108](theorem_registry.md#t108) Uniform single-mode coherent boundary | [T101](theorem_registry.md#t101)、[T102](theorem_registry.md#t102)、[T103](theorem_registry.md#t103)、[T104](theorem_registry.md#t104)、[T106](theorem_registry.md#t106)、[T107](theorem_registry.md#t107)、[T112](theorem_registry.md#t112) |
| [T109](theorem_registry.md#t109) Gamma-weighted complex slicing and exterior Jensen potential | — |
| [T110](theorem_registry.md#t110) Uniform multimode circle lemma | [T106](theorem_registry.md#t106)、[T109](theorem_registry.md#t109) |
| [T111](theorem_registry.md#t111) Quantitative upper bound at fixed M | [T101](theorem_registry.md#t101)、[T102](theorem_registry.md#t102)、[T103](theorem_registry.md#t103)、[T107](theorem_registry.md#t107)、[T110](theorem_registry.md#t110) |
| [T112](theorem_registry.md#t112) Sharp displaced coherent-beam families | — |
| [T113](theorem_registry.md#t113) Entanglement and passive mode-support of sharp examples | [T112](theorem_registry.md#t112) |
| [T114](theorem_registry.md#t114) All pure states: fixed-M sharp boundary theorem | [T111](theorem_registry.md#t111)、[T112](theorem_registry.md#t112) |
| [T115](theorem_registry.md#t115) Tangential obstruction and vanishing extremizing direction | [T102](theorem_registry.md#t102)、[T103](theorem_registry.md#t103)、[T107](theorem_registry.md#t107)、[T110](theorem_registry.md#t110) |
| [T116](theorem_registry.md#t116) Single-photon gap and exclusion of coherent escape in maximization | [T114](theorem_registry.md#t114)、[T117](theorem_registry.md#t117) |
| [T117](theorem_registry.md#t117) Exact scalar numerical enclosures and a Green singular value | — |
| [T118](theorem_registry.md#t118) Floating critical-value diagnostic | — |
| [T201](theorem_registry.md#t201) 损耗归一化与齐次缺陷换算 | — |
| [T202](theorem_registry.md#t202) 真空损耗的 Wigner 核和真空交叉项 | [T201](theorem_registry.md#t201) |
| [T203](theorem_registry.md#t203) 纯态中心化、Orlicz 尾及相对紧性 | [T101](theorem_registry.md#t101)、[T102](theorem_registry.md#t102)、[T201](theorem_registry.md#t201) |
| [T204](theorem_registry.md#t204) 纯输入的损耗负部一致线性化 | [T103](theorem_registry.md#t103)、[T202](theorem_registry.md#t202)、[T203](theorem_registry.md#t203) |
| [T205](theorem_registry.md#t205) 主负区避开一个对数半径圆盘 | [T203](theorem_registry.md#t203) |
| [T206](theorem_registry.md#t206) 衰减权比较 | [T205](theorem_registry.md#t205) |
| [T207](theorem_registry.md#t207) Q03 固定透射率下的输入缺陷效率 | [T201](theorem_registry.md#t201)、[T204](theorem_registry.md#t204)、[T206](theorem_registry.md#t206) |
| [T208](theorem_registry.md#t208) Q04 交叉函数上界 | [T108](theorem_registry.md#t108)、[T204](theorem_registry.md#t204)、[T206](theorem_registry.md#t206) |
| [T209](theorem_registry.md#t209) Q04 偶数 Fock 两能级饱和构造 | [T103](theorem_registry.md#t103)、[T201](theorem_registry.md#t201)、[T202](theorem_registry.md#t202) |
| [T210](theorem_registry.md#t210) Q04 输入缺陷的精确交叉极限 | [T208](theorem_registry.md#t208)、[T209](theorem_registry.md#t209) |
| [T211](theorem_registry.md#t211) 输入缺陷的两个迭代极限 | [T108](theorem_registry.md#t108)、[T202](theorem_registry.md#t202)、[T207](theorem_registry.md#t207) |
| [T212](theorem_registry.md#t212) 截断扰动的 Gamma 径向支配 | — |
| [T213](theorem_registry.md#t213) Q06 中心化截止斜率小于 1 时效率消失 | [T204](theorem_registry.md#t204)、[T205](theorem_registry.md#t205)、[T212](theorem_registry.md#t212) |
| [T214](theorem_registry.md#t214) Q06 中间截止的显式两能级下界 | [T103](theorem_registry.md#t103)、[T201](theorem_registry.md#t201) |
| [T215](theorem_registry.md#t215) Q06 中心化截止斜率至少 2 恢复锐值 | [T108](theorem_registry.md#t108)、[T214](theorem_registry.md#t214) |
| [T216](theorem_registry.md#t216) 混态输出缺陷控制输入真空泄漏 | [T201](theorem_registry.md#t201)、[T202](theorem_registry.md#t202) |
| [T217](theorem_registry.md#t217) 向量 Orlicz 控制与 Wigner 对角尾 | [T102](theorem_registry.md#t102)、[T103](theorem_registry.md#t103)、[T216](theorem_registry.md#t216) |
| [T218](theorem_registry.md#t218) 环境取值产生固定损耗的额外高斯衰减 | [T217](theorem_registry.md#t217) |
| [T219](theorem_registry.md#t219) 固定损耗下输出缺陷效率与超线性速率 | [T216](theorem_registry.md#t216)、[T217](theorem_registry.md#t217)、[T218](theorem_registry.md#t218)、[T220](theorem_registry.md#t220) |
| [T220](theorem_registry.md#t220) 位移宇称核与半透射 Husimi 恒等式 | [T201](theorem_registry.md#t201)、[T202](theorem_registry.md#t202) |
| [T221](theorem_registry.md#t221) 固定损耗的绝对 Wigner 范数上界 | [T220](theorem_registry.md#t220) |
| [T222](theorem_registry.md#t222) 半透射以上有一段全局 Wigner–Husimi 比较 | [T219](theorem_registry.md#t219)、[T220](theorem_registry.md#t220)、[T221](theorem_registry.md#t221) |
| [T223](theorem_registry.md#t223) 逃向无穷远的小缺陷负盘和精确正性阈值 | [T201](theorem_registry.md#t201)、[T220](theorem_registry.md#t220) |
| [T224](theorem_registry.md#t224) 联合损耗及中心化截止的可推直接推论 | [T202](theorem_registry.md#t202)、[T206](theorem_registry.md#t206)、[T210](theorem_registry.md#t210)、[T213](theorem_registry.md#t213)、[T214](theorem_registry.md#t214)、[T215](theorem_registry.md#t215) |
| [T225](theorem_registry.md#t225) 无条件的高斯衰减系数为正 | — |
| [T226](theorem_registry.md#t226) 输出半阶缺陷的近无损联合交叉问题（开放） | — |
| [T301](theorem_registry.md#t301) 实验室 Fock 定阶锐指数 | [T101](theorem_registry.md#t101)、[T411](theorem_registry.md#t411) |
| [T302](theorem_registry.md#t302) 实验室 Fock 次对数抑制和阶次充分性 | [T101](theorem_registry.md#t101)、[T103](theorem_registry.md#t103)、[T108](theorem_registry.md#t108) |
| [T303](theorem_registry.md#t303) 实验室真空与单光子子空间的全局极值 | [T301](theorem_registry.md#t301)、[T412](theorem_registry.md#t412)、[T431](theorem_registry.md#t431) |
| [T304](theorem_registry.md#t304) 有限维分母及截断误差证书 | [T103](theorem_registry.md#t103)、[T301](theorem_registry.md#t301)、[T302](theorem_registry.md#t302)、[T439](theorem_registry.md#t439) |
| [T305](theorem_registry.md#t305) 实际最大点中心化的定阶锐指数 | [T101](theorem_registry.md#t101)、[T411](theorem_registry.md#t411) |
| [T306](theorem_registry.md#t306) 中心化 cutoff 对数阈值的交叉核查 | [T213](theorem_registry.md#t213)、[T214](theorem_registry.md#t214)、[T215](theorem_registry.md#t215) |
| [T307](theorem_registry.md#t307) 损耗多项式精确符号与对抗序列 | [T202](theorem_registry.md#t202)、[T209](theorem_registry.md#t209)、[T220](theorem_registry.md#t220)、[T301](theorem_registry.md#t301)、[T411](theorem_registry.md#t411) |
| [T308](theorem_registry.md#t308) 错误的中心化及 Hilbert 后验替代 | — |
| [T309](theorem_registry.md#t309) 单模纯态无损有限缺陷超额与匹配余项阶 | [T103](theorem_registry.md#t103)、[T108](theorem_registry.md#t108) |
| [T401](theorem_registry.md#t401) 数态半阶严格界 | [T402](theorem_registry.md#t402) |
| [T402](theorem_registry.md#t402) 数态四阶矩与奇偶递推证书 | — |
| [T403](theorem_registry.md#t403) 真空与单光子相干叠加及其混合 | [T404](theorem_registry.md#t404)、[T405](theorem_registry.md#t405) |
| [T404](theorem_registry.md#t404) 同类态的位移旋转、概率混合与等号 | [T401](theorem_registry.md#t401)、[T405](theorem_registry.md#t405) |
| [T405](theorem_registry.md#t405) 莱斯系数与 Wallis 比较 | — |
| [T406](theorem_registry.md#t406) 所有高于半阶的真空近邻反例 | — |
| [T407](theorem_registry.md#t407) 高阶有限低能量见证 | [T406](theorem_registry.md#t406) |
| [T408](theorem_registry.md#t408) 任意单模态的仿射普适界 | [T409](theorem_registry.md#t409) |
| [T409](theorem_registry.md#t409) 保留相位的宇称界及 Fourier 谐波控制 | — |
| [T410](theorem_registry.md#t410) 独立态双线性系数一的反例 | — |
| [T411](theorem_registry.md#t411) 有限纯态的高斯多项式等价式 | — |
| [T412](theorem_registry.md#t412) 严格反例的 Fejér 截断与混态传递 | [T103](theorem_registry.md#t103) |
| [T413](theorem_registry.md#t413) 每个固定光子截止的真空严格邻域 | [T101](theorem_registry.md#t101)、[T411](theorem_registry.md#t411) |
| [T414](theorem_registry.md#t414) 分离相干束的早期充分条件 | — |
| [T415](theorem_registry.md#t415) 有限 Hermite 空间的半阶数值搜索 | — |
| [T416](theorem_registry.md#t416) 半阶原猜想和统一缺陷常数 | — |
| [T417](theorem_registry.md#t417) 单光子固定多项式方向的二阶变分 | [T411](theorem_registry.md#t411) |
| [T418](theorem_registry.md#t418) 513 次多项式严格超过单光子比值且低于一 | [T411](theorem_registry.md#t411) |
| [T419](theorem_registry.md#t419) 平方整函数和位移单光子的保真度间隙 | — |
| [T420](theorem_registry.md#t420) 平方类内有限多项式无局部极大 | [T412](theorem_registry.md#t412) |
| [T421](theorem_registry.md#t421) 偶宇称纯态的位移单光子保真度间隙 | — |
| [T422](theorem_registry.md#t422) 四种偶宇称远距种子搜索 | — |
| [T423](theorem_registry.md#t423) 数态混合无次数限制的缺陷常数 | [T402](theorem_registry.md#t402)、[T404](theorem_registry.md#t404) |
| [T424](theorem_registry.md#t424) 重根奇次延伸所需的圆平均界 | [T439](theorem_registry.md#t439) |
| [T425](theorem_registry.md#t425) 所有整数的大次数位移一致极限 | [T424](theorem_registry.md#t424)、[T443](theorem_registry.md#t443)、[T444](theorem_registry.md#t444) |
| [T426](theorem_registry.md#t426) 重根从 1 到 64 的统一严格覆盖 | [T424](theorem_registry.md#t424)、[T441](theorem_registry.md#t441)、[T445](theorem_registry.md#t445) |
| [T427](theorem_registry.md#t427) 固定次数的负二阶性质推广至全空间 | [T417](theorem_registry.md#t417)、[T428](theorem_registry.md#t428) |
| [T428](theorem_registry.md#t428) 任意压缩真空方向的非解析首项 | [T411](theorem_registry.md#t411) |
| [T429](theorem_registry.md#t429) 非解析首项的有限参数严格证书 | [T428](theorem_registry.md#t428) |
| [T430](theorem_registry.md#t430) 压缩边界层的可选浮点求积 | — |
| [T431](theorem_registry.md#t431) 任意固定非真空有限 Fock 多项式可严格上升 | [T411](theorem_registry.md#t411) |
| [T432](theorem_registry.md#t432) 非对称复系数环带的严格有限诊断 | [T411](theorem_registry.md#t411) |
| [T433](theorem_registry.md#t433) 全空间缺陷比的有限先验上界 | [T101](theorem_registry.md#t101)、[T412](theorem_registry.md#t412) |
| [T434](theorem_registry.md#t434) 位移后的 F¹ 紧性判据与条件存在 | [T103](theorem_registry.md#t103)、[T431](theorem_registry.md#t431) |
| [T435](theorem_registry.md#t435) 固定波包的远距分裂公式 | [T103](theorem_registry.md#t103)、[T412](theorem_registry.md#t412) |
| [T436](theorem_registry.md#t436) 分裂的同型、相干束及阈值判据 | [T435](theorem_registry.md#t435) |
| [T437](theorem_registry.md#t437) 假定极大态存在的驻点与 Wigner 零集 | [T103](theorem_registry.md#t103) |
| [T438](theorem_registry.md#t438) 强收敛的多尺度严格上升与光子矩 | [T103](theorem_registry.md#t103)、[T431](theorem_registry.md#t431) |
| [T439](theorem_registry.md#t439) 中点缺陷的精确恒等与负部等价 | [T411](theorem_registry.md#t411) |
| [T440](theorem_registry.md#t440) 逐中点比较被二次式反驳 | [T439](theorem_registry.md#t439) |
| [T441](theorem_registry.md#t441) 平方多项式及重根族的精确缺陷系数 | [T439](theorem_registry.md#t439) |
| [T442](theorem_registry.md#t442) 原始偶次证书及任意偶次数的大位移 | [T441](theorem_registry.md#t441) |
| [T443](theorem_registry.md#t443) 偶数重根大次数的位移一致常数 | [T441](theorem_registry.md#t441)、[T444](theorem_registry.md#t444) |
| [T444](theorem_registry.md#t444) Laguerre 增长指标的统一端点控制 | [T424](theorem_registry.md#t424)、[T441](theorem_registry.md#t441) |
| [T445](theorem_registry.md#t445) 一次多项式比值的最大者 | [T405](theorem_registry.md#t405) |
| [T446](theorem_registry.md#t446) Gaussian 单光子轨道上压缩严格降低比值 | — |
| [T447](theorem_registry.md#t447) 任意偶二次多项式的严格比较 | [T411](theorem_registry.md#t411) |
| [T448](theorem_registry.md#t448) 多边形零点的平方族数值试探 | — |
| [T449](theorem_registry.md#t449) STFT 约定及连续 Gaussian 窗口搜索等价 | — |
| [T450](theorem_registry.md#t450) Gaussian 窗口搜索的 32 个固定种子 | [T449](theorem_registry.md#t449) |
| [T451](theorem_registry.md#t451) 联合系数及压缩搜索的 36 个端点和假阳性 | [T449](theorem_registry.md#t449) |
| [T452](theorem_registry.md#t452) 非共振高次扰动的精确分子分母首项 | [T411](theorem_registry.md#t411) |
| [T453](theorem_registry.md#t453) 真空方向退化的连续极限比 | [T452](theorem_registry.md#t452) |
| [T454](theorem_registry.md#t454) 远距任意形状纯高斯束的锐缺陷上界 | [T435](theorem_registry.md#t435)、[T455](theorem_registry.md#t455) |
| [T455](theorem_registry.md#t455) 压缩态核、圆周能量与对角补偿 | — |
| [T456](theorem_registry.md#t456) 单光子是全态最大者的候选 | [T418](theorem_registry.md#t418)、[T427](theorem_registry.md#t427)、[T428](theorem_registry.md#t428)、[T431](theorem_registry.md#t431)、[T445](theorem_registry.md#t445)、[T446](theorem_registry.md#t446) |
| [T457](theorem_registry.md#t457) 逃逸和极值路线尚未完成的边界 | — |
| [T458](theorem_registry.md#t458) 相干统一定理配套证书及临界值诊断 | — |
| [T459](theorem_registry.md#t459) 逃逸机制的失败变体 | [T410](theorem_registry.md#t410)、[T428](theorem_registry.md#t428)、[T431](theorem_registry.md#t431)、[T434](theorem_registry.md#t434)、[T436](theorem_registry.md#t436)、[T452](theorem_registry.md#t452) |
| [T460](theorem_registry.md#t460) 相干统一定理的临界值坐标对照 | — |

## 关键范围与更正

- T401 的数态严格界依赖 T402 的四阶矩证书。T402 的矩与递推独立成立。
- T425 的全整数渐近使用偶支 T443。T443 以 T444 统一端点估计闭合。T424 的圆平均权独立于 T444。T442 的早期证书独立于覆盖扩大的 T426。
- T224、T305、T309 是新增储备。主链不调用这些条目。
- T226 是输出缺陷的联合问题。T210、T219 是背景对照，未提供该命题的证明或反例。
- T457 的全局紧化仍开放。近相干逃逸这一分支已由 T116 排除。
- T117 和 T458 是精确标量证书。T118 和 T460 是同一有限求积诊断，仅作辅助核验。
