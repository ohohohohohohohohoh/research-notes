# 能否从热发射判断相干完美吸收？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

测量只用输出端口的光子计数。十端口算例中，两台吸收能力不同的器件，在理想模型下有相同的前四阶计数统计。

- [基础研究笔记](research_note.pdf)与[源文件](research_note.tex)讨论需要关联的端口数及时间模式数。
- [串扰补充稿](crosstalk_note.pdf)与[曲线](crosstalk_figure.pdf)研究耦合如何使环相位进入可测统计。
- [分步复算说明](REPRODUCE.txt)给出热占据数、转移率和目标判错率等约定。

## 在本目录复算

```sh
wolframscript -file verify.wl
wolframscript -file threshold_bound.wl
python -X utf8 crosstalk_numerics.py --threshold
```

最后一项用区间界核对五次独立测量下、等先验判错率首次降到三分之一时的阈值。这是给定器件模型的计算结果。
