# 单比特成像何时损失判别能力？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

同一像素接收两粒光子，单比特读出只能留下一个亮点。计数发生变化后，决定两幅已知图像谁更可能的证据却未必变化。

先看[研究笔记](one_bit_photon_order.pdf)中的镜像模板，再用[符号检查](one_bit_photon_order.wl)对照似然比、首个非零项和分帧结果。这里限定于给定模板的判决问题。

## 在本目录复算

```sh
wolframscript -file one_bit_photon_order.wl
```
