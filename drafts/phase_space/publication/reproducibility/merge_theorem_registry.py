"""Merge and verify the four theorem ledgers using the Python standard library.

Run from any directory:
    python publication/reproducibility/merge_theorem_registry.py
    python publication/reproducibility/merge_theorem_registry.py --check
Paths stored in JSON are relative to the workspace root. The original ledgers
remain the record of the first audit's statements, conventions and ratings.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
from urllib.parse import quote

PUBLICATION = Path(__file__).resolve().parents[1]
ROOT = PUBLICATION.parent
STATUS = {
    "CHECKED": "命题所需的论证或有限证书已核验",
    "SOURCE_PROVED": "有书面证明，证据范围以条目所列复核为准",
    "NUMERIC_ONLY": "仅有限数值证据",
    "CONJECTURE": "命题或开放问题尚未解决",
    "GAP_FOUND": "所给证明存在缺口",
    "REJECTED": "所陈述命题有反例或明确错误",
}
REQUIRED = (
    "statement", "assumptions", "space", "normalization", "pure_mixed", "modes",
    "defect", "cutoff", "limit_order", "proof_source", "dependencies",
    "symbolic_numerical_evidence", "preliminary_novelty", "physical_scope",
)
BARGMANN = (
    "ℏ=1；α_j=(x_j+ip_j)/√2；Bargmann kernel label a=ᾱ，Wigner 坐标 z=2ᾱ；"
    "dμ=π^(−s)d^(2s)α。A=∫|f|dγ_s，dγ_s=(2π)^(−s)e^(−|z|²/2)dV；"
    "m=π^(−s)∫|f|²e^(−|z|²)dV，D=A²−m，N=‖W‖₁−m。"
    "迹一时 d_phys=D/m，投影归一 A=1 时 d̂=D/A²=d_phys/(1+d_phys)。"
)
TRACE = (
    "ℏ=1，α=(x+ip)/√2，dμ=d²α/π；q=⟨α|ρ|α⟩、W=2Tr(ρΠ_α)，"
    "D(ρ)=(½∫√q dμ)²−1、N(ρ)=‖Wρ‖₁−1。真空环境；η 为功率透射率。"
)
F1 = "Bargmann 纯态空间 F¹_s={整函数 f:A(f)<∞}，Hilbert 范数平方 m。"
NO_CUTOFF = "无光子数硬截断；证明中的 S 为相空间局部化半径。"
CENTERED = "单模输入按某一全局相干重叠最大点位移后，Fock 最高光子数不超过 M；M≤1 时正缺陷集合为空。"
PHOTON = "实验室原 Fock 基，未做 Weyl 中心化；N 为源稿的最高光子编号。"
PHYS_DEFECT = "0<d_phys=D/m<∞。若采用 A=1，物理阈值 δ 映为 δ/(1+δ)。"
IN_DEFECT = "分母 d_in=D(ρ)=D(f)/m(f) 为迹一输入缺陷；分子 N(L_ηρ) 为输出两倍 Wigner 负体积。"
OUT_DEFECT = "分母 d_out=D(σ)，σ=L_ηρ；分子 N(σ)。仅在 0<d_out<∞ 时取商。"
LOSS_INPUT_SPACE = "单模有限输入 Husimi 半阶缺陷的纯态 F¹_1，允许任意 Fock 支撑。"
LOSS_OUTPUT_SPACE = "单模谐振子 Hilbert 空间上的任意迹一非负算符；不要求输入半阶缺陷、平均光子数或秩有限。"

# Edges point from actual prerequisites to the claim. Contextual comparisons,
# reproductions and later reinforcements live in RELATED, not in the proof DAG.
DEPS = {
    101: [], 102: [101], 103: [101, 102], 104: [], 105: [],
    106: [105], 107: [104, 109], 108: [101, 102, 103, 104, 106, 107, 112],
    109: [], 110: [106, 109], 111: [101, 102, 103, 107, 110],
    112: [], 113: [112], 114: [111, 112], 115: [102, 103, 107, 110],
    116: [114, 117], 117: [], 118: [],
    201: [], 202: [201], 203: [101, 102, 201], 204: [103, 202, 203],
    205: [203], 206: [205], 207: [201, 204, 206],
    208: [108, 204, 206], 209: [103, 201, 202], 210: [208, 209],
    211: [108, 202, 207], 212: [], 213: [204, 205, 212],
    214: [103, 201], 215: [108, 214], 216: [201, 202],
    217: [102, 103, 216], 218: [217], 219: [216, 217, 218, 220],
    220: [201, 202], 221: [220], 222: [219, 220, 221], 223: [201, 220],
    224: [202, 206, 210, 213, 214, 215], 225: [], 226: [],
    301: [101, 411], 302: [101, 103, 108], 303: [301, 412, 431],
    304: [103, 301, 302, 439], 305: [101, 411], 306: [213, 214, 215],
    307: [202, 209, 220, 301, 411], 308: [], 309: [103, 108],
    401: [402], 402: [], 403: [404, 405], 404: [401, 405], 405: [],
    406: [], 407: [406], 408: [409], 409: [], 410: [], 411: [],
    412: [103], 413: [101, 411], 414: [], 415: [], 416: [],
    417: [411], 418: [411], 419: [], 420: [412], 421: [], 422: [],
    423: [402, 404], 424: [439], 425: [424, 443, 444], 426: [424, 441, 445],
    427: [417, 428], 428: [411], 429: [428], 430: [],
    431: [411], 432: [411], 433: [101, 412], 434: [103, 431],
    435: [103, 412], 436: [435], 437: [103], 438: [103, 431],
    439: [411], 440: [439], 441: [439], 442: [441], 443: [441, 444],
    444: [424, 441], 445: [405], 446: [], 447: [411], 448: [],
    449: [], 450: [449], 451: [449], 452: [411], 453: [452],
    454: [435, 455], 455: [], 456: [418, 427, 428, 431, 445, 446],
    457: [], 458: [], 459: [410, 428, 431, 434, 436, 452], 460: [],
}
RELATED = {
    105: [104, 109], 117: [458], 118: [105, 460], 216: [101],
    221: [219], 225: [218], 226: [210, 219], 303: [445],
    305: [301], 306: [114], 308: [101, 302], 309: [214, 453],
    408: [404], 416: [108, 114, 222, 412], 417: [428], 421: [419],
    426: [442], 430: [428], 442: [426], 456: [433],
    457: [116, 413, 425, 426, 431, 434, 436, 454],
    458: [117, 460], 460: [105, 118],
}
AUDIT_DERIVED = {224, 305, 309}
COH_SINGLE = {104, 108, 117, 118}
LOSS_MAIN_REVIEWED = set(range(202, 221)) - {206, 218}
OUT_GROUP = set(range(216, 224)) | {225, 226}

# Exact substrings of rows in the originality matrix. Match the row after
# rendering the group label, so renumbering in the document is harmless.
NOVELTY_MARKERS = {
    "I": "I. 固定有限模数的无损相干边界",
    "IIa": "IIa. 输入缺陷归一的固定损耗",
    "IIb": "IIb. 输出缺陷的固定纯损耗",
    "III": "III. 中心化 Fock 最高光子数的对数临界",
    "output-global": "的全局 \\(\\eta_0>1/2\\) 区间",
    "lab-fixed": "固定未中心化 \\(N\\) 的锐渐近",
    "lab-growth": "未中心化的增长截断",
    "photon-family": "二维截断 \\(M_1\\) 及单光子 Gaussian 轨道",
    "global-bound": "全局弱常数改进",
    "coherent-multiplet": "相干猫多束分离的充分条件",
    "midpoint": "中点余量与指定子类的系数 1 证书",
    "photon-variation": "单光子二阶型、远环见证与平方子类",
    "escape-variation": "任意有限 Fock 多项式的逃逸变分与尺度系数",
    "squeeze-response": "压缩真空扰动的非解析首项",
    "splitting-compactness": "两束分裂等式、驻点必要条件和紧性",
    "gaussian-splitting": "任意远距压缩 Gaussian 束的锐界",
    "finite-and-numeric": "有限反例传递与压缩/多项式搜索",
    "attribution": "可用于主文的归属措辞",
}
GROUPS = {
    "I": [*range(101, 119), 309, 458, 460],
    "IIa": [*range(201, 212), 307],
    "IIb": [*range(216, 221), 223, 225, 226],
    "III": [*range(212, 216), 224, 305, 306, 308],
    "output-global": [221, 222],
    "lab-fixed": [301, 413],
    "lab-growth": [302, 304],
    "photon-family": [303, 401, 402, 403, 404, 405, 423, 445, 446],
    "global-bound": [408, 409, 410, 433],
    "coherent-multiplet": [406, 407, 414],
    "midpoint": [411, 424, 425, 426, *range(439, 445), 447],
    "photon-variation": [417, 418, 419, 420, 421, 456],
    "escape-variation": [431, 432, 438, 452, 453, 459],
    "squeeze-response": [427, 428, 429, 430],
    "splitting-compactness": [434, 435, 436, 437, 457],
    "gaussian-splitting": [454, 455],
    "finite-and-numeric": [412, 415, 422, 448, 449, 450, 451],
    "attribution": [416],
}
NOVELTY_CONTEXT = {224: ["IIa"], 305: ["lab-fixed"], 307: ["III"], 309: ["III"],
                   406: ["attribution"], 407: ["attribution"], 456: ["escape-variation"],
                   457: ["gaussian-splitting", "midpoint"]}

# Additional analytical sources in the manuscript, audits or reviewer reports.
# Archived originals can already be recovered from each input row.
LOSS_COVERAGE = {
    201: ((1, 15), (5, 11), (13, 27, 13, 33)),
    202: ((1, 15), (16, 16), (34, 39, 19, 33)),
    203: ((25, 42), (15, 15), (28, 34, 19, 33)),
    204: ((43, 55), (16, 16), (32, 34, 19, 33)),
    205: ((57, 61), (17, 17), (34, 34, 41, 47)),
    206: ((57, 66), (17, 18), (34, 34, 19, 27)),
    207: ((17, 23), (17, 17), (23, 34, 19, 23)),
    208: ((57, 66), (18, 18), (34, 39, 19, 27)),
    209: ((68, 78), (19, 19), (26, 34, 41, 47)),
    210: ((17, 23), (18, 19), (34, 39, 3, 9)),
    211: ((79, 80), (21, 21), (26, 34, 49, 55)),
    212: ((97, 102), (25, 27), (19, 35, 41, 43)),
    213: ((97, 104), (25, 27), (19, 35, 41, 43)),
    214: ((105, 137), (28, 28), (19, 35, 41, 43)),
    215: ((127, 139), (28, 29), (19, 35, 41, 43)),
    216: ((149, 164), (35, 35), (28, 34, 29, 33)),
    217: ((165, 173), (35, 37), (32, 34, 29, 33)),
    218: ((175, 192), (36, 36), (43, 45, 29, 33)),
    219: ((141, 200), (35, 37), (28, 34, 19, 33)),
    220: ((202, 209), (38, 38), (37, 39, 3, 9)),
    221: ((209, 214), (38, 39), (None, None, None, None)),
    222: ((209, 214), (39, 39), (None, None, None, None)),
    223: ((216, 225), (40, 40), (None, None, None, None)),
    224: (None, (31, 31), (None, None, None, None)),
    225: ((180, 192), (36, 36), (None, None, None, None)),
    226: ((225, 225), (40, 40), (None, None, None, None)),
}

COH_DATA = {
    101: ("最大重叠处位移且真空系数归一，已有 FNT 定量稳定性。", "定量小缺陷，不需要取极限。", "把异相缺陷转成相干重叠和中心化扰动质量。"),
    102: ("1+h 已在最大重叠处中心化，d>0；E 为可测集。", "d_j→0 可取强子列；先 j→∞ 后尾半径趋∞。", "小缺陷的中心化归一扰动稳定，保留远区的必要幅度信息。"),
    103: ("f,g,h∈F¹_s；线性化另需中心化且 d 小。", "移动半径 S²=log(1/d)/8；固定 S 的论证先 d→0 后 S→∞。", "定位 Wigner 负部，分出远区真空干涉和二次扰动的尾。"),
    104: ("平面径向 Green 核；次调和 V 多项式增长；S≥2。", "核通量取 r↓0，外区估计在固定 S 上。", "对一模高斯振幅建立局部化势核。"),
    105: ("每条切片上的多项式 p 满足 p(0)=0，b≠0；G 满足对应 q 的 Jensen 平均恒等式。", "值平面角积分，临界点按分布与弧长换元处理。", "把一个负投影和所有投影的角平均置于同一比较。"),
    106: ("k 为非负 C² 截断权，满足 −kΔlog k≤Q 的高斯尾支配。", "先内半径到零、再外半径升至 1/2；平滑先于两个极限。", "以统一曲率误差控制中心负部超过边界振幅平均的可能性。"),
    107: ("中心化 h 无总次数 0、1 项，S>0；用相应 Gamma 径向律。", "S→∞ 时由单调收敛得到完整 Jensen 能量。", "扣除中心区的正 Husimi 能量，吸收平方 Hilbert 质量。"),
    108: ("全单模纯 F¹_1，正有限缺陷，S 随 d 移动时取 d 足够小。", "物理 δ↓0；解析检查可先固定 d 再解除 Fejér 近似。", "给出纯态统一锐边界与有限缺陷余项。"),
    109: ("方向在复单位球面取概率平均；S≥max(2,2√(s−1))。", "固定 s 后取径向界；原点通量取 r↓0。", "保留多模的径向概率权，覆盖纠缠态切片。"),
    110: ("逐切片多项式 p(0)=0，S 达到与 s 有关的门槛。", "遵循 T106 的两个 Green 核极限。", "为所有方向提供同一弧长平均误差。"),
    111: ("中心化 h，d>0 小，固定有限 s。", "先令 Fejér 次数增长到 ∞ 取得固定态，再控制 δ↓0。", "对所有固定模数纯态给出一致近相干上界。"),
    112: ("固定有限 s，t,L>0，各相干中心位于独立模方向。", "先固定 t>0 令 L→∞，再 t↓0，随后以对角序列满足阈值。", "弱远包干涉实现全部固定模数的锐负体积效率。"),
    113: ("固定 s≥2，给定模式二分，t,L>0；任意无源酉模旋转。", "支撑与 Schmidt 秩针对每个有限 t,L；锐性极限另见 T112。", "给出跨任意给定二分的纯态纠缠锐例，并量化真实活动模数。"),
    114: ("固定任意正整数 s，允许任意纯态模间相关性，正缺陷。", "δ↓0 时固定 s；常数与邻域可依赖 s。", "得到纯态近相干统一界以及严格局部的 Wigner–Husimi 比较。"),
    115: ("中心化序列 h_j/√d_j 在 F¹_s 上取强聚点。", "先固定 S 作 j→∞，再作 S→∞；极值序列最终强趋零。", "说明固定切向扰动不能承载锐负性。"),
    116: ("归一化单光子张量 s−1 个真空，并比较同空间纯态全局序列。", "选 2/π<c<R₁ 后固定充分小邻域；极大化序列再取 liminf。", "排除靠缺陷消失得到全局上确界。"),
    117: ("标量精确区间与特定 Green 路径；交错级数向外夹逼。", "幂级数/奇数平方和按非负项或有理余项处理。", "认证单光子与边界的间隙，并核对一个可积奇性。"),
    118: ("一个固定四次多项式与 b₀=−1/2 的两条积分路径。", "有限数值求积；不给一般误差界或取极限定理。", "数值诊断临界值处物理和平移逆根积分的吻合。"),
}
LOSS_ORDER = {
    201: "等式，无极限。",
    202: "η∈[0,1] 精确通道恒等式；端点分别真空与恒等。",
    203: "d_j↓0 后选强子列；证明先控制固定球再令其半径趋∞。",
    204: "d↓0 时全 η∈[0,1] 均匀；反证子列先固定 S 再 S→∞。",
    205: "小中心化 d>0，对全部负部非零点统一定位。",
    206: "固定 d、0<η≤1；联合极限见 T208。",
    207: "先固定 η∈[0,1)，再 δ↓0；η=0 的输入分母域仍非空。",
    208: "δ↓0 且 η→1，(1−η)L_δ→λ∈[0,∞]；先对缺陷邻域取 supremum 再取 limsup。",
    209: "先选 t 随 δ 下降如 t=δ/3；k 随 t 增长，余项在 η∈[0,1] 一致。",
    210: "δ↓0 与 η→1 联合，(1−η)L_δ→λ∈[0,∞]，e^(−∞)=0。",
    211: "固定 δ 取 η↑1 由 L¹ 连续及压缩；比较先 δ↓0 和先 η↑1 的两个迭代极限。",
    212: "固定半径比较；支配可用于 M 随 δ 增长的路径。",
    213: "δ↓0，limsup M/L_δ<1；统一控制 0<d_in≤δ。",
    214: "固定辅助 c′<c，先 δ↓0；再令 c′↑c；c↓1 与 c↑2 是 G 的单侧极限。",
    215: "固定任意 1<c′<2，先 δ↓0 再作 c′↑2；覆盖从低于 2 的比值路径。",
    216: "固定 η>0，d_out 小；先在输出最大点中心化。",
    217: "固定 η，d_out↓0；移动盘尾通过任意 L 的定量界控制。",
    218: "固定 0<η<1。先择 l∈(0,1) 使 b(l)>0；最优选择随 η。",
    219: "固定 0<η<1 后 δ↓0。常数、幂次以及小邻域可依赖 η。",
    220: "η=1/2 代入精确核；η=0 单独处理，η>0 保持位移协变。",
    221: "固定 1/2<η<1；Tonelli 后收敛几何和。",
    222: "取 η↓1/2 时对所有有限正输出缺陷先最大化；η₀ 非显式。",
    223: "固定 η>1/2，ε↓0 使负盘中心逃远并且输出缺陷趋零。",
    224: "联合 δ↓0、η→1 及 (1−η)L_δ→λ；全恢复分支再取辅助 c′↑2。",
    225: "无极限，显式有限参数反例。",
    226: "联合 δ↓0、η→1；可问是否按 (1−η)L_δ 得到路径独立输出极限。",
}
CUTOFF_ORDER = {
    301: "固定实验室 N，再 δ↓0；不可把次序交换。",
    302: "必要界沿 N=o(log(1/d̂))；构造 t↓0；两个迭代极限分别按顺序取。",
    303: "固定每个 N 先取极大；之后 N↑∞；跨阶严格改善允许 K>N 非相邻。",
    304: "固定 N 的量词消去和区间算法；近似 ε 只在 D(P)>2K 下使用。",
    305: "固定中心化 M≥2 再 δ↓0；投影和迹一阈值给同一领项。",
    306: "δ↓0 与 M=M(δ)，在全恢复支路上最终把辅助斜率从下方送至 2。",
    307: "各固定次数先计算精确通道公式；Q04 则 k 随 δ 增长。",
    308: "中心化反例大位移 a→∞；尾反例 k→∞。",
    309: "固定 τ>0 后 L→∞；对邻域用 t=δ/3，δ↓0。",
}
COVERAGE_SCOPE = {
    221: "储备技术界。loss.md 与英文补充中含解析推导，一审 A/B 未单列独立核验这一全局范数结论。",
    222: "补充材料储备。有桥接论证与原稿定理；一审范围主要是固定输出的局部边界。",
    223: "补充材料储备。有局部解析见证及通道阈值核对；保留源册级别。",
    224: "审计新增储备。独立损耗审计给出联合证明；未经过另一位模拟同行逐步复核。",
    225: "仅拒绝 b(l)>0 的全参数读法；采用使 b(l)>0 的 l 后 T218–T219 有效。",
    226: "原分册 REJECTED 指直接换分母的推理。输出缺陷问题本身开放，不能把未经证明的推理当作反例。",
    305: "审计新增储备。截断审计给出解析推导；未经过另一位模拟同行逐步复核。",
    306: "Q06 在截断分册的交叉核查。总体证明级别以 T213–T215 为主，此条保留分册原级。",
    309: "审计新增储备。截断审计给出解析下界和有限数值压力检查；未经过另一位模拟同行逐步复核。",
}
CORE = {108, 111, 112, 113, 114, 115, 207, 210, 211, 213, 214, 215, 219}
CORE_SUPPORT = {*range(101, 108), 109, 110, 116, 117, *range(201, 207),
                208, 209, 212, 216, 217, 218, 220}

# Standalone finite diagnostic references still carry their source-program
# locations in addition to input data, whose binary file has no line numbers.
COH_PATHS = {
    "single": "wigner_husimi/coherent_uniform.tex",
    "multi": "wigner_husimi/coherent_multimode.tex",
    "coherent_uniform_check.py": "wigner_husimi/coherent_uniform_check.py",
}
LEDGERS = ("coherent", "loss", "cutoff", "reserve")
MATRIX = "publication/novelty_matrix.md"
LOSS_AUDIT = "publication/audit_parts/loss.md"
LOSS_SUPP = "publication/peer_review/round3_snapshot/supplement_parts/loss.tex"
COH_SUPP = "publication/peer_review/round3_snapshot/supplement_parts/coherent.tex"
REVIEW_A = "publication/peer_review/A_round1.md"
REVIEW_B = "publication/peer_review/B_round1.md"

RESERVE_MEANING = {
    401: "排除全部单一非真空数态作为半阶猜想的反例。",
    402: "给出数态全次数比较所需的显式矩与递推证书。",
    403: "控制真空—单光子制备子空间及其混合的半阶缺陷。",
    404: "把相应纯态比较推广到常用的概率混合制备及位移、相位旋转。",
    405: "将真空—单光子子空间的比较化为 Rice 矩及可认证的级数系数。",
    406: "说明把 Husimi Rényi 阶提高至半阶以上会使原型比较在真空近邻失败。",
    407: "给出有限、低平均光子数的高阶 Rényi 反例。",
    408: "对全态给出弱于猜想的全局可用上界。",
    409: "在宇称积分中保留相位，控制一般态比值的谐波贡献。",
    410: "排除把原猜想直接加强成两个独立态之间的双线性估计。",
    411: "可在有限 Fock 系数上计算同一半阶缺陷和 Wigner 负体积。",
    412: "允许把严格反例传给有限 Fock 制备，或者把纯态统一界传给统计混合。",
    413: "说明固定实验室硬截止下，真空近邻的负体积相对半阶缺陷很小。",
    414: "给定包距及幅度比例时，识别可直接验证的多相干叠加族。",
    415: "有限 Hermite 搜索提供候选态与有限分辨率线索。",
    416: "区分单模全局猜想、等号分类和更强的普适增量缺陷比。",
    417: "刻画单光子在每个固定有限多项式方向上的局部变分与位移零模。",
    418: "给出可有限 Fock 实现、比单光子效率更高的严格见证。",
    419: "整函数平方的零点重数限制其与位移单光子的保真度。",
    420: "平方子类内可用弱高次数项提升有限多项式的比值。",
    421: "偶宇称制备与任何位移单光子保持定量的保真度间隔。",
    422: "扫描有限偶宇称种子及压缩，不提供连续参数上的上界。",
    423: "为 Fock 对角态及位移数态混合给出严格低于 1 的统一缺陷效率。",
    424: "重根整函数的圆平均下界在奇次中保留可控正缺陷。",
    425: "在所有零点位置上，高次重根族的最大效率仍严格低于 1。",
    426: "严格覆盖有限一段光子次数以及连续的根位置。",
    427: "固定压缩方向足以展示单光子有限次数二阶展开失去全空间适用性。",
    428: "压缩真空耦合到单光子可产生比二次项强的非解析远尾贡献。",
    429: "在明确的固定尺度与全部扰动相位上给出可复算的非解析项证书。",
    430: "有限尺度数值可显示向解析边界层极限接近的趋势。",
    431: "每个非真空有限光子支撑纯态均可由更远的高次环带严格改善。",
    432: "检验非对称复系数态的有限环带上是否出现负 Wigner 干涉。",
    433: "虽未证明系数 1，全空间 Wigner–Husimi 缺陷比较至少有有限系数。",
    434: "把全局最优态的存在归约为位移后的振幅紧化及缺陷下界。",
    435: "分离波包的全平面交叉 Wigner 范数控制其远距效率。",
    436: "定量说明同型或含相干包的分裂何时能提高原比值或越过系数 1。",
    437: "为假定存在的最佳纯态给出可检验的驻点方程与零集约束。",
    438: "多尺度远环可在所有固定光子矩有限的无限支撑纯态中提高比值。",
    439: "以非负的 Wigner 中点余量重写全平面的半阶比较。",
    440: "明确排除逐中点版上界，原积分比较仍然可成立。",
    441: "平方与重根族的 Husimi 缺陷可逐个系数计算。",
    442: "对给定有限偶次数和普适大位移支路给出连续参数的严格比较。",
    443: "量化高偶次数重根族在所有位移参数上最强的半阶缺陷效率。",
    444: "控制同时增长的 Laguerre 指标，避免只证明固定系数时漏掉整体最坏方向。",
    445: "确定真空—单光子纯态平面上的最优增量效率。",
    446: "单光子轨道的压缩增加 Husimi 幅度代价而保持 Wigner 负体积。",
    447: "给任意偶二次 Bargmann 纯态连续系数域的严格半阶比较。",
    448: "对多边形零点平方族的有限网格筛选，仅产生数值候选。",
    449: "用 STFT 改变高斯窗口来计算同一物理态的压缩 Husimi 泛函。",
    450: "比较固定态在圆形与压缩高斯窗口下的有限搜索结果。",
    451: "通过精化网格检验联合态系数及压缩搜索的浮点候选。",
    452: "量化弱高次环带的 Wigner 增益和 Husimi 代价在非共振尺度上的首项。",
    453: "给出相干真空两能级构造随环带尺度变化的连续极限效率。",
    454: "给多束分离任意纯高斯形状的一类锐逃逸界。",
    455: "将分离压缩束的交叉 Wigner 范数约化为圆盘及圆周核能量。",
    456: "有限严格见证排除单光子作为全空间最佳态，保留指定子类的最优性。",
    457: "定位全局取到性与异形分裂仍缺的步骤。",
    458: "精确区间认证单光子值相对纯态相干边界的间隙。",
    459: "记录已经排除的强推论，防止把局部或单支路结论用作全局猜想。",
    460: "用固定临界值的两种坐标求积作数值诊断。",
}
RESERVE_DEFECT = {
    406: "比较 log W 和 Rényi-η Husimi 过剩；η 为 Rényi 阶，不是损耗透射率。",
    407: "比较 log W 和 Rényi-3/4 Husimi 过剩；无损耗。",
    410: "交叉 Wigner 除以两个 Husimi 幅度范数的乘积；本条不取单态缺陷比。",
    414: "比较 W/B；陈述中的 D 是相干中心最小间距。",
    419: "位移单光子的最大保真度，无正缺陷商。",
    421: "与任意位移单光子的最大保真度，无正缺陷商。",
    449: "比较 W 和 B 的 STFT 规范，无需正缺陷阈值。",
    458: "标量区间和系数证书，无新的态或缺陷阈值。",
    460: "固定切片积分的数值对照，无态空间缺陷极限。",
}


def resolve_record_path(name: str) -> Path:
    """Preserve original provenance names while resolving files inside the package."""
    parts = Path(name).parts
    if parts[0] == "wigner_husimi":
        return PUBLICATION.joinpath("frozen_sources", *parts[1:])
    if parts[0] == "publication":
        return PUBLICATION.joinpath(*parts[1:])
    return ROOT / name


def read_text(rel_path: str) -> str:
    return resolve_record_path(rel_path).read_text(encoding="utf-8-sig")


def source(path: str, start: int | None = None, end: int | None = None,
           role: str = "原始来源") -> dict:
    if start is not None and end is None:
        end = start
    return {"path": Path(path).as_posix(), "start_line": start, "end_line": end, "role": role}


def parse_ranges(path: str, value: str) -> list[dict]:
    result = []
    for part in value.split(","):
        first, _, last = re.sub(r"[–—]", "-", part).strip().partition("-")
        result.append(source(path, int(first), int(last) if last else int(first)))
    return result


def original_sources(group: str, row: dict) -> list[dict]:
    if group == "coherent":
        items = []
        for part in row["source"].split(";"):
            key, spans = part.strip().split(" ", 1)
            items.extend(parse_ranges(COH_PATHS[key], spans))
        return items
    if group in {"loss", "cutoff"}:
        return [source(ref["file"], ref["start"], ref["end"]) for ref in row["sources"]]
    items = []
    for ref in row["proof_source"]:
        filename, _, spans = ref.partition(":")
        path = f"wigner_husimi/{filename}"
        items.extend(parse_ranges(path, spans) if spans else [source(path, role="二进制数据")])
    return items


def section_source(path: str, heading: str, role: str) -> dict:
    lines = read_text(path).splitlines()
    start = next(i for i, line in enumerate(lines, 1) if heading in line)
    prefix = re.match(r"^#+", lines[start - 1]).group()
    end = next((i - 1 for i, line in enumerate(lines[start:], start + 1)
                if re.match(rf"^#{{1,{len(prefix)}}} ", line)), len(lines))
    return source(path, start, end, role)


def group_for(num: int) -> str:
    matches = [name for name, entries in GROUPS.items() if num in entries]
    if len(matches) != 1:
        raise ValueError(f"T{num} should map to exactly one novelty group, got {matches}")
    return matches[0]


def matrix_rows() -> dict:
    lines = read_text(MATRIX).splitlines()
    groups = {}
    for key, marker in NOVELTY_MARKERS.items():
        hits = [i for i, line in enumerate(lines, 1) if marker in line]
        if len(hits) != 1:
            raise ValueError(f"Expected one novelty row mentioning {marker!r}, got {hits}")
        groups[key] = {"group": key, "label": marker, **source(MATRIX, hits[0], role="原创性矩阵")}
    return groups


def theorem_id(number: int) -> str:
    return f"T{number:03}"


def scope_fields(group: str, num: int, row: dict) -> dict:
    if group == "coherent":
        assumptions, order, meaning = COH_DATA[num]
        scalar = num in {104, 105, 106, 107, 109, 110, 117, 118}
        return {
            "assumptions": assumptions,
            "space": F1 if not scalar else f"复平面 Green/切片辅助问题，作用于 {F1}",
            "normalization": BARGMANN,
            "pure_mixed": "纯态；切片与数值诊断为辅助数学对象。" if scalar else "纯态，允许任意模间相关性。",
            "modes": 1 if num in COH_SINGLE else "固定任意有限整数 s≥1" if num != 113 else "固定有限整数 s≥2",
            "defect": ("辅助步骤无独立缺陷阈值；与后续正缺陷比值证明同一规范。"
                       if scalar else PHYS_DEFECT),
            "cutoff": NO_CUTOFF,
            "limit_order": order,
            "physical_scope": meaning,
        }
    if group == "loss":
        output = num in OUT_GROUP
        input_protocol = 203 <= num <= 215 or num == 224
        auxiliary = num == 225
        no_ratio = num in {201, 202, 220, 221}
        return {
            "assumptions": row["hypotheses"],
            "space": (LOSS_INPUT_SPACE if input_protocol else "实参数的高斯权估计。" if auxiliary
                      else LOSS_OUTPUT_SPACE),
            "normalization": TRACE + (" " + BARGMANN if input_protocol or num in {201, 216, 217, 218} else ""),
            "pure_mixed": ("纯输入；η<1 的输出一般混合。" if input_protocol else
                           "纯测试输入；严格损耗后输出混合。正性阈值部分适用任意迹一输入。" if num == 223 else
                           "标量辅助判断。" if auxiliary else "任意迹一纯态或混态输入。"),
            "modes": 1,
            "defect": (IN_DEFECT if input_protocol else "本条讨论 b(l) 的符号，无独立缺陷量。"
                       if auxiliary else "本条无正缺陷阈值，只要通道或归一定义成立。" if no_ratio
                       else OUT_DEFECT if output else "归一、通道恒等式或迹质量；未取正缺陷商。"),
            "cutoff": (CENTERED if num in {212, 213, 214, 215, 224} else
                       "显式证明族用 0 与随 δ 增长的 2k 两项；问题本身无硬截断。" if num == 209 else
                       "负盘见证的输入限真空—单光子；普适阈值覆盖全部迹一输入。" if num == 223 else NO_CUTOFF),
            "limit_order": LOSS_ORDER[num],
            "physical_scope": row["meaning"],
        }
    if group == "cutoff":
        centered = num in {305, 306}
        return {
            "assumptions": (row["hypotheses"].replace("固定 N", "固定 M") if num == 305
                            else row["hypotheses"]),
            "space": "单模纯态 Bargmann 空间和指定 Fock 多项式类。",
            "normalization": BARGMANN,
            "pure_mixed": "纯态；T307 的损耗输出可混合。" if num == 307 else "纯态。",
            "modes": 1,
            "defect": (IN_DEFECT if centered or num == 307 else
                       PHYS_DEFECT if num == 309 else "0<d̂=D/A²；等价于 A=1 的正缺陷。"),
            "cutoff": (CENTERED if centered else PHOTON if num in {301, 302, 303, 304} else
                       "比较实验室固定次与随缺陷增长偶数能级，详见 T209。" if num == 307 else
                       "用增长多项式对中心化与尾估计作反例；无预设统一 cutoff。" if num == 308 else
                       "问题本身无硬截断；证明族最高光子数为 2k，随 L→∞。"),
            "limit_order": CUTOFF_ORDER[num],
            "physical_scope": row["meaning"],
        }
    mixed = {
        403: "纯态或混态，支撑于所述两维空间。",
        404: "指定纯态的概率混合，含 Fock 对角态。",
        408: "任意迹一纯态或混态；有限 B 域作比值。",
        410: "两组各自归一的纯高斯态，比较交叉 Wigner。",
        412: "纯态近似和严格反例传递；一致界可通过谱分解传给混态。",
        416: "原猜想为任意单模密度算符；纯态等价归约和增强命题见陈述。",
        423: "Fock 对角态或位移数态的概率混合。",
        433: "纯态全空间并经谱混合控制混态。",
        458: "标量辅助证书。", 460: "固定多项式的数值辅助对象。",
    }
    fields = {name: row[name] for name in ("assumptions", "space", "normalization", "modes", "cutoff", "limit_order")}
    if num == 425:
        fields["assumptions"] = fields["assumptions"].replace("T424、T442–T444。", "T424、T443、T444。")
    if num == 454:
        fields["assumptions"] += " 上界允许不同交叉对有相同中点；仅锐性构造选用所有无序对中点互异。"
    return fields | {
        "pure_mixed": mixed.get(num, "单模纯态或其辅助数学对象；特殊族以陈述为准。"),
        "defect": RESERVE_DEFECT.get(num, row["defect"]),
        "physical_scope": RESERVE_MEANING[num],
    }


def enrich_sources(group: str, num: int, row: dict) -> tuple[list[dict], list[dict]]:
    proof_refs = original_sources(group, row)
    review_refs = []
    if group == "coherent":
        audit = "publication/audit_parts/coherent.md"
        proof_refs.append(section_source(audit, f"### T{num} ", "独立分析审计"))
        if num not in {117, 118}:
            first, last = {101: (64, 102), 102: (102, 143), 103: (139, 168),
                           104: (169, 242), 105: (244, 312), 106: (310, 365),
                           107: (367, 395), 108: (367, 441), 109: (169, 242),
                           110: (244, 365), 111: (367, 441), 112: (479, 527),
                           113: (527, 536), 114: (45, 62), 115: (443, 478),
                           116: (537, 546)}[num]
            proof_refs.append(source(COH_SUPP, first, last, "英文补充"))
        if num in CORE | CORE_SUPPORT:
            review_refs.append(source(REVIEW_A, 28, 35, "内部 A 分析复核范围"))
            review_refs.append(source(REVIEW_B, 13, 27, "内部 B 物理与规范复核范围"))
    elif group == "loss":
        supplement, audit, peer = LOSS_COVERAGE[num]
        supplement = {202: (40, 43), 205: (57, 62), 206: (62, 66),
                      209: (68, 80), 211: (80, 80), 214: (105, 139)}.get(num, supplement)
        if supplement:
            proof_refs.append(source(LOSS_SUPP, *supplement, role="英文补充"))
        if num == 202:
            proof_refs.append(source(LOSS_SUPP, 202, 209, role="英文补充：通道的位移宇称表达"))
        proof_refs.append(source(LOSS_AUDIT, *audit, role="独立分析审计"))
        if peer[0] is not None:
            review_refs.extend([source(REVIEW_A, peer[0], peer[1], "内部 A 分析复核范围"),
                                source(REVIEW_B, peer[2], peer[3], "内部 B 物理与规范复核范围")])
    elif group == "cutoff":
        ranges = {301: (19, 46), 302: (47, 54), 303: (55, 63), 304: (64, 74),
                  305: (77, 82), 306: (83, 92), 307: (93, 103), 308: (77, 103),
                  309: (105, 148)}
        role = "审计新增证明" if num in AUDIT_DERIVED else "独立截断审计"
        proof_refs.append(source("publication/audit_parts/cutoff.md", *ranges[num], role=role))
    else:
        proof_refs.append(section_source("publication/audit_parts/reserve.md",
                                         f"## T{num} ", "储备审计"))
    return proof_refs, review_refs


def evidence(group: str, num: int, row: dict) -> dict:
    if group == "coherent":
        result = {"details": row["verification"],
                  "programs": ["publication/verification_logs/coherent_audit/audit.wl"],
                  "execution_logs": ["publication/verification_logs/coherent_audit/audit.log"]}
        if num == 118:
            result["programs"].append("wigner_husimi/coherent_uniform_check.py")
            result["execution_logs"].append("publication/verification_logs/coherent_audit/source_python_rerun.log")
        return result
    if group == "loss":
        return {"details": row["checks"],
                "programs": ["publication/verification_logs/loss_audit/independent_loss.wl"],
                "execution_logs": ["publication/verification_logs/loss_audit/independent_loss.log"]}
    if group == "cutoff":
        logs = re.findall(r"publication/verification_logs/cutoff_audit/[^（\s]+\.txt",
                          "\n".join(row["checks"]))
        return {"details": row["checks"],
                "programs": ["publication/verification_logs/cutoff_audit/cutoff_audit.wl"],
                "execution_logs": list(dict.fromkeys(logs))}
    base = dict(row["symbolic_numerical_evidence"])
    base["programs"] = [p if "/" in p else f"wigner_husimi/{p}" for p in base["programs"]]
    base["execution_logs"] = [f"publication/{p}" if p.startswith("verification_logs/") else p
                              for p in base["execution_logs"]]
    return base


def status_for(group: str, num: int, original: str) -> tuple[str, str]:
    if num == 226:
        return "CONJECTURE", COVERAGE_SCOPE[num]
    if num in {305, 309}:
        return "SOURCE_PROVED", COVERAGE_SCOPE[num] + " 总表以待独立二审的书面证明评级，分册 CHECKED 原样保留。"
    if num in LOSS_MAIN_REVIEWED and original == "SOURCE_PROVED":
        return (
            "CHECKED",
            "提升依据为损耗审计的逐步解析核验、英文独立证明及内部 A/B 在所注明的数学和物理范围内复核。"
            "分册原级随出处保留。CAS 仅核对其中的等式、符号和特例。",
        )
    if num in COVERAGE_SCOPE:
        return original, COVERAGE_SCOPE[num]
    if original == "NUMERIC_ONLY":
        return original, "有限数值实验或求积的复跑。无全称解析证明。"
    if group == "coherent" and original == "CHECKED":
        return original, "依据独立相干边界解析审计。主链另有英文独立证明和内部 A/B 的相应分析与规范复核。"
    if group == "loss" and original == "CHECKED":
        return original, "依据损耗审计的逐步解析和明确的精确等式证书；CAS 仅供核验计算子步骤。"
    if group == "cutoff" and original == "CHECKED":
        return original, "依据截断分册的解析核查或明确有限证书。储备条目保留其出版范围。"
    return original, "保留分册级别；所列证据按其有限范围解读。"


def conventions(group: str, num: int, row: dict) -> tuple[str, str]:
    title, statement = row["title"], row["statement"]
    if group == "coherent":
        statement = re.sub(r"(?<![A-Za-z0-9])M(?![A-Za-z0-9])", "s", statement)
    if num == 112:
        statement = statement.replace("Mt", "s t")
        statement += " The trace-one defect tends to 2P_s(t)/(1+s t²), while the A=1 defect above is d̂."
    if num in {108, 114}:
        statement += (" In the trace-one convention, a physical defect threshold δ sets d̂≤δ/(1+δ)."
                      " The limit and the logarithmic upper-error order therefore agree in the two conventions.")
    if num == 226:
        title = "输出半阶缺陷的近无损联合交叉问题（开放）"
        statement = (
            "设 B_out(δ,η)=sup N(L_ηρ)/D(L_ηρ)，上确界遍及任意单模迹一输入、"
            "0<D(L_ηρ)≤δ。在 δ↓0、η→1 且 (1−η)log(1/δ)→λ 时，"
            "B_out 是否具有路径独立极限以及其函数值均未确定。"
            "T210 已证的是输入缺陷交叉。当前材料既未证明输出极限存在，也未排除。"
        )
    if num == 305:
        statement = re.sub(r"(?<![A-Za-z0-9])N(?![A-Za-z0-9])", "M", statement)
    if num == 309:
        statement = re.sub(r"\bs\b", "τ", statement)
    if num == 457:
        statement = (
            "开放：一般异形非高斯分裂与强重叠多尺度的锐控制、最优 F¹ 序列在位移下的紧化、"
            "全空间极值是否取到、平方子类最优值，以及重根次数 64 至未显式 n₀ 的全位移桥。"
            "在后来已核验的 T116 中，固定模数纯态极大化序列的 liminf D>0 已解决；剩余条件是紧化。"
        )
    return title, statement


def make_record(group: str, row: dict, matrix: dict) -> dict:
    identifier = row["id"]
    num = int(identifier[1:])
    status, basis = status_for(group, num, row["status"])
    title, statement = conventions(group, num, row)
    refs, reviews = enrich_sources(group, num, row)
    original_deps = row.get("dependencies", [])
    external = [entry for entry in original_deps
                if not re.match(r"^T\d{3}\b", entry) and ".tex" not in entry and entry not in {
                    "lossless coherent boundary", "全空间无损纯态边界定理", "无损纯态边界定理",
                    "Wigner 交叉项 A×A 连续界", "中心化紧性与负区线性化",
                    "逃逸变分", "escape_variation 定理 1（严格提升部分）",
                }]
    if num == 101:
        external.append("Frank–Nicola–Tilli, arXiv:2307.14089v3, Theorem 3 and Remark 12.")
    if num in {425, 443}:
        external.append("Aptekarev–Tulyakov 的固定指标 Laguerre Lᵖ 渐近；随阶增长的指标由 T444 控制。")
    if num in AUDIT_DERIVED:
        scope = "审计新增储备；未获第二人独立分析复核"
    elif num in CORE:
        scope = "主结果或主链推论"
    elif num in CORE_SUPPORT:
        scope = "主结果的工具或证书"
    else:
        scope = "储备材料"
    local_limit = row.get("limitations")
    if num == 226:
        local_limit = (
            "固定 η 的 T219 估计在 η↑1 时退化。未证是否存在路径独立的输出交叉极限。"
            "λ=0 的混态无损端点亦无主定理。"
        )
    keys = [group_for(num), *NOVELTY_CONTEXT.get(num, [])]
    return {
        "id": identifier,
        "title": title,
        "statement": statement,
        **scope_fields(group, num, row),
        "proof_source": refs,
        "dependencies": [theorem_id(key) for key in DEPS[num]],
        "external_dependencies": external,
        "related_results": [theorem_id(key) for key in RELATED.get(num, [])],
        "status": status,
        "status_basis": basis,
        "analytical_review": reviews,
        "symbolic_numerical_evidence": evidence(group, num, row),
        "preliminary_novelty": row.get("preliminary_novelty", row.get("novelty")),
        "novelty_matrix": [matrix[key] for key in keys],
        "publication_scope": scope,
        "audit_derived": num in AUDIT_DERIVED,
        "limitations": local_limit or "适用范围以陈述和来源所列条件为准。",
        "provenance": {
            "registry": f"publication/audit_parts/registry_{group}.json",
            "original_status": row["status"],
            "original_statement": row["statement"],
            "original_dependencies": original_deps,
            **({"original_scope": row["scope"]} if "scope" in row else {}),
        },
    }


def verify_ref(ref: dict, line_counts: dict[str, int]) -> None:
    path = resolve_record_path(ref["path"])
    if not path.is_file():
        raise FileNotFoundError(f"Unresolved reference: {ref}")
    start, end = ref["start_line"], ref["end_line"]
    if start is None and end is None:
        if ref["role"] != "二进制数据":
            raise ValueError(f"Line span missing: {ref}")
        return
    if ref["path"] not in line_counts:
        line_counts[ref["path"]] = len(read_text(ref["path"]).splitlines())
    if not (isinstance(start, int) and isinstance(end, int) and
            1 <= start <= end <= line_counts[ref["path"]]):
        raise ValueError(f"Line span outside file: {ref} ({line_counts[ref['path']]} lines)")


def validate(records: list[dict]) -> None:
    identifiers = {record["id"] for record in records}
    if len(identifiers) != len(records) or identifiers != {theorem_id(num) for num in DEPS}:
        raise ValueError("Duplicate, missing or unknown theorem IDs")
    line_counts: dict[str, int] = {}
    for record in records:
        identifier = record["id"]
        if any(key not in record or record[key] in {None, ""}
               for key in REQUIRED if key not in {"dependencies", "proof_source", "symbolic_numerical_evidence"}):
            raise ValueError(f"Incomplete entry {identifier}")
        if (record["status"] not in STATUS or record["provenance"]["original_status"] not in STATUS or
                not record["proof_source"] or not isinstance(record["symbolic_numerical_evidence"], dict)):
            raise ValueError(f"Missing or invalid evidence/status: {identifier}")
        if not all(isinstance(record[key], list) for key in ("dependencies", "related_results", "novelty_matrix")):
            raise ValueError(f"Non-machine-readable relationships for {identifier}")
        for edge in ("dependencies", "related_results"):
            if identifier in record[edge] or not set(record[edge]) <= identifiers:
                raise ValueError(f"Unknown target or self reference in {identifier}: {record[edge]}")
            if len(record[edge]) != len(set(record[edge])):
                raise ValueError(f"Duplicate target in {identifier}: {record[edge]}")
        for ref in record["proof_source"] + record["analytical_review"] + record["novelty_matrix"]:
            verify_ref(ref, line_counts)
        for ref in record["novelty_matrix"]:
            row = read_text(ref["path"]).splitlines()[ref["start_line"] - 1]
            if ref["label"] not in row:
                raise ValueError(f"Novelty group text changed for {identifier}")
        if not record["novelty_matrix"]:
            raise ValueError(f"Novelty group missing for {identifier}")
        for key in ("programs", "execution_logs"):
            for path in record["symbolic_numerical_evidence"][key]:
                if not resolve_record_path(path).is_file():
                    raise FileNotFoundError(f"Missing evidence for {identifier}: {path}")
        if not resolve_record_path(record["provenance"]["registry"]).is_file():
            raise FileNotFoundError(f"Missing ledger for {identifier}")
    deps = {record["id"]: record["dependencies"] for record in records}
    complete: set[str] = set()

    def visit(current: str, ancestors: tuple[str, ...]) -> None:
        if current in ancestors:
            raise ValueError("Dependency cycle: " + " -> ".join((*ancestors, current)))
        if current not in complete:
            for parent in deps[current]:
                visit(parent, (*ancestors, current))
            complete.add(current)

    for start in sorted(deps):
        visit(start, ())


def ref_link(ref: dict, label: str | None = None) -> str:
    relative = os.path.relpath(resolve_record_path(ref["path"]), PUBLICATION).replace("\\", "/")
    target = quote(relative, safe="/.")
    start, end = ref["start_line"], ref["end_line"]
    span = str(start) if start == end else f"{start}–{end}"
    label = label or Path(ref["path"]).name
    if start is not None:
        target += f"#L{start}" + ("" if start == end else f"-L{end}")
        label += f" 第 {span} 行"
    return f"[{label}]({target})"


def evidence_link(path: str) -> str:
    return ref_link(source(path, role="核验附件"))


def id_link(identifier: str, path: str = "") -> str:
    return f"[{identifier}]({path}#{identifier.lower()})"


def row_text(value: object) -> str:
    return str(value).replace("|", r"\|").replace("\n", " ")


def render_markdown(records: list[dict]) -> str:
    counts = Counter(record["status"] for record in records)
    out = [
        "# 定理登记总表",
        "",
        "> **历史研究登记，草稿。** 英文补充的行号对应[第三轮模拟审阅快照](peer_review/round3_snapshot/supplement_parts/)。[现稿](supplement.pdf)另有扩展，条目评级沿用原登记。",
        "",
        f"共 {len(records)} 条。" + "、".join(f"`{key}` {value}" for key, value in counts.items()) + "。",
        "",
        r"主文用 \(s\) 表示固定模数，用 \(M\) 表示最大重叠点中心化后的 Fock 最高光子数。"
        r"实验室截止保留原稿的 \(N\)。迹一缺陷 \(d_{\mathrm{phys}}\) 对应 \(A=1\) 缺陷 "
        r"\(\widehat D=d_{\mathrm{phys}}/(1+d_{\mathrm{phys}})\)。",
        "",
        "本表保留各分册原级并列出总表评级的依据。内部 A/B 分别覆盖数学链与物理规范，"
        "具体范围见各条目的链接。Wolfram 日志核对形式等式、符号或有限证书，"
        "全空间估计、临界值与极限的论证见解析来源。",
        "",
        "重建及校验见 [合并脚本](reproducibility/merge_theorem_registry.py)。"
        "另见 [机器可读登记](theorem_registry.json) · [依赖图](dependency_graph.md) · "
        "[原创性矩阵](novelty_matrix.md)。",
        "",
        "## 评级说明",
        "",
        *[f"- `{status}` · {description}" for status, description in STATUS.items()],
        "",
        "## 索引",
        "",
        "| ID | 命题 | 总表级别 | 分册原级 | 位置 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for r in records:
        out.append(f"| {id_link(r['id'])} | {row_text(r['title'])} | `{r['status']}` | "
                   f"`{r['provenance']['original_status']}` | {r['publication_scope']} |")
    labels = {
        "assumptions": "假设", "space": "空间", "normalization": "归一化", "pure_mixed": "纯态或混态",
        "modes": "模数", "defect": "缺陷", "cutoff": "光子截断", "limit_order": "极限次序",
        "preliminary_novelty": "原创性初判", "physical_scope": "物理意义", "limitations": "范围备注",
    }
    for r in records:
        out.extend(["", f'<a id="{r["id"].lower()}"></a>', "", f"## {r['id']} {r['title']}", "",
                    r["statement"].replace("](", "] ("), "",
                    f"总表 `{r['status']}`，分册 `{r['provenance']['original_status']}`。"
                    f" {r['status_basis']}", ""])
        out.extend(f"- **{label}**　{r[key]}" for key, label in labels.items())
        for key, label in (("dependencies", "本地证明依赖"), ("related_results", "相关条目")):
            refs = "、".join(id_link(identifier) for identifier in r[key]) or "无"
            out.append(f"- **{label}**　{refs}")
        if r["external_dependencies"]:
            out.append("- **外部或标准输入**　" + " · ".join(r["external_dependencies"]))
        out.append("- **来源**　" + " · ".join(ref_link(ref) for ref in r["proof_source"]))
        if r["analytical_review"]:
            out.append("- **内部复核范围**　" + " · ".join(ref_link(ref, ref["role"]) for ref in r["analytical_review"]))
        out.append("- **原创性矩阵**　" + " · ".join(ref_link(ref, ref["group"]) for ref in r["novelty_matrix"]))
        check = r["symbolic_numerical_evidence"]
        description = check.get("details", check.get("assessment", ""))
        if isinstance(description, list):
            description = " · ".join(description)
        if check.get("numeric_detail"):
            description = f"{description} {check['numeric_detail']}"
        files = " · ".join(evidence_link(path) for path in check["programs"] + check["execution_logs"])
        out.append("- **核验记录**　" + " ".join(piece for piece in (description, files) if piece))
        out.append(f"- **原始分册**　{evidence_link(r['provenance']['registry'])}")
    return "\n".join(out) + "\n"


GRAPH_NODES = {
    101: "Wehrl 稳定性", 102: "中心化紧性", 103: "Wigner 尾", 105: "值平面投影",
    106: "Green 比较", 107: "内区能量", 108: "单模锐界", 109: "Gamma 切片",
    110: "多模圆平均", 111: "无损锐上界", 112: "分离锐例", 114: "固定模数锐值",
    202: "纯损耗核", 204: "一致线性化", 206: "密度衰减权", 207: "固定损耗输入效率",
    208: "交叉上界", 209: "递增偶数态", 210: "输入交叉函数", 212: "Gamma 尾",
    213: "截断小于斜率一", 214: "中间斜率下界", 215: "截断至少斜率二",
    216: "输出纯化", 217: "向量尾", 218: "固定损耗指数", 219: "固定损耗输出效率",
    220: "半透射恒等式",
}


def graph_text(records: list[dict]) -> str:
    out = [
        "# 定理依赖图",
        "",
        "本文件保留此前审计记录。2026 年 12 月 3 日终轮的无损混态锐系数、猫态损耗证明、条件制备推论、文献判读及待签事项见[最终修改报告](FINAL_REVISION_REPORT.md)和[作者确认清单](AUTHOR_CONFIRMATION.md)。",
        "",
        "",
        "有向边 `前置条目 → 推出命题` 表示实际证明依赖。"
        "对照例、数值复跑、历史归属和开放问题的背景列在总表的相关条目中。",
        "",
        "## 主链",
        "",
        "```mermaid",
        "flowchart LR",
    ]
    for num, title in GRAPH_NODES.items():
        key = theorem_id(num)
        out.append(f'  {key}["{key} {title}"]')
    for num in GRAPH_NODES:
        out.extend(f"  {theorem_id(prerequisite)} --> {theorem_id(num)}"
                   for prerequisite in DEPS[num] if prerequisite in GRAPH_NODES)
    out.extend(["```", "", "## 完整依赖邻接表", "", "| 条目 | 证明依赖 |", "| --- | --- |"])
    for r in records:
        causes = "、".join(id_link(key, "theorem_registry.md") for key in r["dependencies"]) or "—"
        out.append(f"| {id_link(r['id'], 'theorem_registry.md')} {row_text(r['title'])} | {causes} |")
    out.extend([
        "",
        "## 关键范围与更正",
        "",
        "- T401 的数态严格界依赖 T402 的四阶矩证书。T402 的矩与递推独立成立。",
        "- T425 的全整数渐近使用偶支 T443。T443 以 T444 统一端点估计闭合。"
        "T424 的圆平均权独立于 T444。T442 的早期证书独立于覆盖扩大的 T426。",
        "- T224、T305、T309 是新增储备。主链不调用这些条目。",
        "- T226 是输出缺陷的联合问题。T210、T219 是背景对照，未提供该命题的证明或反例。",
        "- T457 的全局紧化仍开放。近相干逃逸这一分支已由 T116 排除。",
        "- T117 和 T458 是精确标量证书。T118 和 T460 是同一有限求积诊断，仅作辅助核验。",
    ])
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate files without rewriting them")
    args = parser.parse_args()
    matrix = matrix_rows()
    records = []
    for group in LEDGERS:
        path = f"publication/audit_parts/registry_{group}.json"
        for row in json.loads(read_text(path)):
            records.append(make_record(group, row, matrix))
    records.sort(key=lambda record: record["id"])
    validate(records)
    outputs = {
        "theorem_registry.json": json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        "theorem_registry.md": render_markdown(records),
        "dependency_graph.md": graph_text(records),
    }
    for name, content in outputs.items():
        path = PUBLICATION / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                parser.error(f"Stale or missing output: {path}")
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
    counts = Counter(record["status"] for record in records)
    print(f"Validated {len(records)} theorem records with line references and an acyclic dependency graph.")
    print(" ".join(f"{key}={counts[key]}" for key in STATUS))


if __name__ == "__main__":
    main()
