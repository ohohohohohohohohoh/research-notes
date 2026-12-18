# 有限傅里叶支撑如何限制 Chern 数？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

两条脚本各自处理不同的约束。先确定允许改变的系数，再比较相应的极值。

- [矩形截断与构造](verify_chern_bound.wl)核对两轨道周期体模型中的复根计数、探针与显式构造。半宽为 2 和 3 的例子给出绝对 Chern 数 18。
- [第 14 壳层计算](chern_shell14.wl)固定脚本中的 S207 杂化项，仅改变指定壳层以内的质量项。结果 52 只适用于这组约束。脚本首部注明了所用模型来源。

## 在本目录复算

```sh
wolframscript -file verify_chern_bound.wl
wolframscript -file chern_shell14.wl
```
