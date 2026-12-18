# 一台固定的分束器能禁止多少个输出？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

固定一端的输入光子数和器件透射率，改变另一端的输入。这里统计所有允许输入中概率恰为零的有序输出。两个这样的事件可能来自不同的计数直方图。

**先读 [英文主稿](manuscript.pdf) 的定理 2**，再看 [LaTeX 源码](manuscript.tex)和[中文背景笔记](interference_zeros.pdf)。中文笔记保留了探索阶段的表述。

| 设置 | 主稿中的结论和限制 |
| --- | --- |
| 一端输入四个光子，透射率无理 | 暗输出至多三个。要有三个，强度比的本原二次最小多项式必须有判别式 21。已有两个的例子，三个是否可达仍开放。 |
| 75∶25 分束器 | 这是有理透射率的独立算例。四个有序输出对应四次曲线整点。[整点证明](quartic_proof.pdf) · [曲线基检验](quartic_basis.m) |

[较早英文稿](history/earlier-four-bound.pdf)给出了无理情形的旧上界四，保留用于比较推导。另见[五零点排除](five_zero_obstruction.pdf)、[六零点排除](six_zero_obstruction.pdf)和[联合局部障碍](joint_local_obstruction.pdf)。

## 在本目录复算

```sh
python -B check_three_zero_bound.py
wolframscript -file three_zero_bound.wl
```

第一条仅用 Python 标准库，第二条用 Wolfram Language。两者以不同方式验证局部证书。完整步骤见 [CERTIFICATES.txt](CERTIFICATES.txt)。其中 Magma 用于单独核实椭圆曲线基，Python 与 Wolfram 检查无法代替该步骤。原[代码许可](LICENSE-code.txt)适用于本项目的原始脚本。
