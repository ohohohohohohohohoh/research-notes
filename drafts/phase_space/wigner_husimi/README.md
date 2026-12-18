# Wigner 与 Husimi 的十一份探索笔记

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

先读[短稿与补充证明](../publication/)，再按问题查找推导。各笔记处于不同阶段。局部边界、有限截断和全空间问题的假设不同。这里保留了反例和尚未解决的方向。

| 主题 | 原稿 | 计算 |
| --- | --- | --- |
| [Wigner 负性、Rényi 熵与高阶反例](proof.pdf) | [TeX](proof.tex) | [Wolfram](verify.wl) |
| [中点相消与逐点估计的障碍](midpoint.pdf) | [TeX](midpoint.tex) | [Wolfram](midpoint.wl) |
| [半阶上界、约化和已知区域](global_half.pdf) | [TeX](global_half.tex) | [Wolfram](global_half.wl) |
| [单光子二阶变分与反例](photon_variation.pdf) | [TeX](photon_variation.tex) | [Wolfram](photon_variation.wl) |
| [高次数变分与极大化序列](escape_variation.pdf) | [TeX](escape_variation.tex) | [Wolfram](escape_variation.wl) |
| [单模相干态附近与有限截断](coherent_uniform.pdf) | [TeX](coherent_uniform.tex) | [Wolfram](coherent_uniform.wl) |
| [多模复直线切片和相干叠加](coherent_multimode.pdf) | [TeX](coherent_multimode.tex) | [Wolfram](coherent_multimode.wl) |
| [真空损耗交叉与对数截断](loss_cutoff.pdf) | [TeX](loss_cutoff.tex) | [Wolfram](loss_cutoff.wl) |
| [按输出缺陷计的损耗问题](loss_output.pdf) | [TeX](loss_output.tex) | [Wolfram](loss_output.wl) |
| [三维 Fock 截断](qutrit.pdf) | [TeX](qutrit.tex) | [Wolfram](qutrit.wl) |
| [四维 Fock 截断](four_level.pdf) | [TeX](four_level.tex) | [Wolfram](four_level.wl) |

## 在本目录复算

```sh
wolframscript -file verify.wl
python midpoint_certificate.py
wolframscript -file qutrit.wl
wolframscript -file four_level.wl
```

本目录 `coherent_uniform` 两个文件是后续版本。追踪旧引文请使用[冻结副本](../publication/frozen_sources/)与[清单](../publication/source_manifest.json)。
