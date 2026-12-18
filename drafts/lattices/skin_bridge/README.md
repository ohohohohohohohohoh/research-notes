# 随机桥怎样改变晶格本征态的强度分布？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

沿两个晶格方向分别放置独立的随机游走桥。每座桥的上升步和下降步等多。用欧氏范数归一化右本征态，考察峰值和逆参与率。

![随机桥模型的强度分布](skin_bridge_intensity.png)

[Wolfram 脚本](verify_skin_bridge.wl)列出边界扭转、跃迁幅度和极限次序，并对有限长度逐一枚举。固定无序强度的热力学极限和强无序极限需分别理解。

## 在本目录复算

```sh
wolframscript -file verify_skin_bridge.wl
```
