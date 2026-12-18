# 张量几何还能用在哪里

**研究草稿** · [25 页手册](output/pdf/tensor_geometry_field_guide.pdf) · [数学附录](METHOD.md) · [低阶统计](ORDER.md)

公开版保留声音实验代码、解码记录和图表，音频只在本地生成。原始路由索引及其两份集合投影没有随仓库发布。手册中关于随包附件的说明对应早期本地版本。

这套材料把原始文献、在明确假设下给出的数学推导、有限数据复算和仍待测试的设想分开。推导未经过同行评议，不作首次发现的主张。

## 三轨混音实验

在此目录安装 NumPy 后运行 `python code/music.py`，再播放本地生成的 `output/sound/three_voices.wav`，对照手册第 22 页。可直接查看[解码记录](data/music.json)。

总长 20.8 秒，单声道，48 kHz，16 位。普通音量即可。

| 时间（秒） | 内容 |
|---|---|
| 0 至 4.8 | 甲的三轨编码混音 |
| 5.2 至 10 | 从甲的混音解出的 8 个音符，重新合成 |
| 10.8 至 15.6 | 乙的三轨编码混音 |
| 16 至 20.8 | 从乙的混音解出的另一条旋律，重新合成 |

A1 至 A3、B1 至 B3 是分轨，后缀 mix 表示按样本直接相加，notes 表示解码后重新发声。每拍 25 个音粒，每轨五种载频。对任意两轨，把一拍的 25 对同步音粒当成无序集合，甲乙每一拍都得到完全相同的表。程序按整个音粒的 PCM 样本散列核对配对表，再对混音 WAV 做频谱解码。时间顺序没有被约束。这里没有声称匿名性、听觉不可分辨性或密码学安全性。

## 复算

在单独的仓库副本中进入本目录执行。实际核验环境为 Windows，Python 3.12.7、NumPy 1.26.4、SciPy 1.13.1，Wolfram 15.0.1。默认检查不需要网络、模型文件和 GPU。Python 计算部分只需 NumPy 和 SciPy，Mathematica 需可用许可。最大枚举步骤会分配数百 MB 内存，建议留出 2 GB。不要用 Python 的 -O 开关禁用断言。

~~~powershell
python -m pip install -r requirements.txt
python rerun.py
~~~

入口程序重算可用模块并在本地生成音频。缺少路由输入时会标出跳过的五个 Python 模块，其余模块与 236 项 Wolfram 检查仍可单独执行。已有的结果会被覆盖，请先核对文件清单。主程序检查各模块的返回状态、关键结果、每套 Wolfram 脚本的通过数及完成标记。完整运行末尾应显示 Wolfram PASS 236。具体 Wolfram 版本和输出在 data 目录中以 _wolfram.txt 结尾的十个文件内。

若命令不在 PATH，脚本会尝试本机默认 WolframScript 安装路径，也可通过环境变量 WOLFRAMSCRIPT 指定可执行文件。可单独重跑下面任意部分。

~~~powershell
python rerun.py --python-only
python rerun.py --wolfram-only
python code/prices.py 8 4
python code/music.py
~~~

只运行 Python 不会产生新的符号核验。只运行 Wolfram 会读取解压包中的 JSON 结果。第三条命令重算 8 人任务仅观察到 4 阶时的最坏倍数 33/28 和一个有理系数证书。

## 原始数据与限制

- 动作数据来自 [D3IL Avoiding](https://huggingface.co/datasets/yongjincho/d3il_avoiding)。固定提交、Parquet 下载地址、SHA-256、窗口和池编号见 data/seams.json。现有相容表足以复算。另从该固定版本的本地原始文件重新核对了 96 条轨迹和 6,144 个相容表元素。若另有原始文件，安装 pandas、pyarrow 后运行 python code/check_seam_source.py 文件路径。程序只读本地文件。
- 若自行持有对应的 `data/routes.npz`，可运行完整的路由实验。四批路由标签由此前对 Gemma 4 26B-A4B 首层的本地计算生成，输入为中文算术模板拟合与留出、代码字符模板、独立单词元。模型哈希见 [provenance.json](data/provenance.json)。路由相关的现有图表与汇总记录保留供阅读。计费模型只涉及所选热门专家的共同输入，不能转述为实机提速。
- 第 13 至 14 页的恢复实验只对固定任务集的可控模拟器发出无误差的二分或三分查询。恢复器的输入为站点数和读数函数。原始数据只被模拟器和最后的比对步骤使用。真实流量变化、测量噪声及其他网络流量会破坏差式。
- 所有光学数值都是理想计算，未经台架实验。第 9 页的 64.43% 针对两套候选等先验、只看空间端口、单次判决。第 12 页的归约针对稠密矩阵的精确形式算术回路。第 20 至 21 页的相位只保留无噪声离散余数，未假设实际测量已解决校准。

## 查找证明和输出

| 问题 | 入口或数据 | 主要核验 |
|---|---|---|
| 六个站点共同求和 | code/verify_fabric.wl | 全部割、最优性对偶、环与树 |
| 动作标签 | code/labels.py，data/labels.json | 一组最优性、两组构造、三角证据 |
| 任意多组的线性容量 | METHOD.md，code/seams.py | 有理基分布、可行下界与全阶公式 |
| 低阶实验一样时如何测光子 | code/optics.py，data/optics.json | 完整光路计数、谱分解、96,000 对参数抽查 |
| 光子和数据库 | code/verify_cycles.wl | 36 对三端口置换和含块矩阵的导数 |
| 总量读数的逆问题 | code/tomography.py | 同一任务集无噪声重放、全量与稀疏恢复 |
| 联合统计与组织 | ORDER.md，code/prices.py | 线性规划、对偶清单、增长阶数 |
| 专家放置 | code/schedule.py、robust.py、independent.py | 低阶代理、全枚举、独立的两半分解 |
| 传感器变换 | code/fourier.py，data/fourier16.json | 16 个基向量与每条边的运算次序 |
| 模数通道 | code/fusion.py，data/fusion.json | 648,000 个对象和失效组合 |
| 声音 | code/music.py，data/music.json | 48 张配对表和 16 个解码音符 |

参数搜索和有限试验不能替代任意规模的证明。一般性结论的推导见手册与两个 Markdown 附录。引用的原始论文和关联数据链接在手册第 25 页。

## 可选排版复现

阅读不需要安装排版环境。要再生成 PDF，需 Windows 的 Microsoft YaHei、Georgia、Arial 与 Consolas，XeLaTeX、xeCJK、Poppler，以及 requirements-paper.txt 中列出的库。按下列顺序运行。

~~~powershell
python -m pip install -r requirements-paper.txt
python build.py
python review_pdf.py
~~~

文件校验清单为 SHA256SUMS.txt，核验解压得到的原始内容可运行 python verify_files.py。重跑实验会重写日志，软件版本、数值末位和 PDF 的生成时间可改变文件哈希。完整性检查宜在首次重算前进行。
