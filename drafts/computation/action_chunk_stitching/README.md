# 两处接缝都能配上，整段动作就能接通吗？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

把 D3IL Avoiding 的 96 条轨迹按固定规则分成三组，每组 32 条。对相邻窗口分别找最大匹配，再要求两处接缝共用同一个中间片段，并限制每个片段至多使用一次。

| 接缝容差 | 左侧最多匹配 | 右侧最多匹配 | 最多完整路径 |
| ---: | ---: | ---: | ---: |
| 1 cm | 6 | 4 | 0 |
| 2 cm | 19 | 16 | 11 |
| 4 cm | 29 | 24 | 24 |

2 cm 时，单看相邻配对会高估 5 条。[证书](certificate.json)给出固定划分的可行匹配和最小割，另存 100 个随机划分的差值。这里核对的是窗口相容性，轨迹拼接后的机器人执行表现仍需另测。

## 在本目录复算

```sh
python -X utf8 audit.py --certificate recheck.json
wolframscript -file verify.wl
```

[Python 脚本](audit.py)依赖 NumPy、pandas、PyArrow 和 NetworkX。若临时目录没有缓存，会从 [D3IL Avoiding](https://huggingface.co/datasets/yongjincho/d3il_avoiding) 下载固定版本的 Parquet 并核对 SHA-256。已有原始文件时可加 `--data 文件路径`。仓库未附该数据集。[Wolfram 脚本](verify.wl)可离线核对线性规划。
