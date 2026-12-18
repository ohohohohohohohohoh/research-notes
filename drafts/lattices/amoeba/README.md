# 开边界形状的并集与 Amoeba 谱

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

对二维格点符号及其反向副本，开边界通过删除穿出有限区域的键构造。问题是，改变有限区域形状后所得到的并集能否与体模型的谱刻画相等。

先读[反例构造](amoeba_union_counterexample.wl)，再看[有限半径取到极小值的版本](amoeba_shape_union_finite_min.wl)。检查项包括复能量圆盘、对数半径斜率跳跃和非规则切割。比较前请区分有限谱、极限谱与态密度支撑。

## 在本目录复算

```sh
wolframscript -file amoeba_union_counterexample.wl
wolframscript -file amoeba_shape_union_finite_min.wl
```
