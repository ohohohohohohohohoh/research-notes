# 退相干时钟如何选择非互易输运速度？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

两种时钟可以具有相同的平均等待时间和方差。在非互易耦合下，等待时间的尾部仍可能改变合并计数得到的长时漂移。

[三页笔记](退相干时钟与非互易输运.pdf) · [公式与假设](renewal_transport.tex) · [符号检查](verify.wl) · [有限时间计算](finite_time.py) · [开链计算](open_chain.py)

## 在本目录复算

```sh
wolframscript -file verify.wl
python finite_time.py
python open_chain.py
```

读数时同时看存活权重和归一化质心。有限链、有限时间的数值只用于对照。
