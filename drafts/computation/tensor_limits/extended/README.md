# 神经网络离最优计算结构有多远

**研究草稿** · [28 页报告](output/pdf/neural_architecture_bounds.pdf) · [入门版本](../README.md)

公开版未附原始路由索引。报告中的打包说明对应本地完整版。无索引时，`python code/audit.py` 会明确跳过路由复核，其他部分照常核验。重新生成路由所需的模型和步骤见下文。

研究日期为 2026 年 12 月 14 日。完整报告在 `output/pdf/neural_architecture_bounds.pdf`，28 页，含 28 个书签和 22 个文献链接。第 1 页是结果索引。第 2 页说明 OpenAI 原始定理的范围。第 3 至 20 页是本文的推导和离散实验。第 21 至 22 页区分固定离散任务与真实单卡计时。**建议先读第 23 至 26 页**，它在同一注意力函数上比较逐项扫描、递推和有状态的专家路由，还给出了每个查询读上限下的最小更新总量。第 27 至 28 页说明如何核验、引用范围和出处。

## 先读清楚分母

各表的分母是完成同一输入输出任务、满足同一误差和资源约束的最优成本。在只有上下界时报告区间，不能把区间上端解释为已实现的加速。保留的实数坐标、比特、标量算术门、网络有效载荷和 GPU 时间不可直接换算。第 7 至 13 页分析的在线注意力包含当前项，第 23 至 26 页改为在 4,096 项固定历史上做一次独立查询。开集上的单层状态下界不适用于每层都来自有限词表的整个语言模型。

## 无需模型文件的独立复核

在新目录解压后，从本文件所在目录运行。使用普通 Python，勿启用 `-O` 或 `PYTHONOPTIMIZE`。本机是 Windows、Python 3.12.7。第一条只用标准库。若需要安装离线复核的依赖，可在独立环境运行 `python -m pip install -r requirements.txt`。

```powershell
python check_files.py
python code/audit.py
python code/common_task.py
```

只有在本地补齐对应的 `data/routes.npz` 后，才能执行以下布局复核。

```powershell
python code/check_optimum.py
python code/replay_cap.py
python code/cap_exact.py --verify
```

- `check_files.py` 对随包文件逐一校验 SHA-256，清单记录同一次打包的内容。它不提供第三方签名。请在重新生成数据或重建报告前运行。
- `audit.py` 复核 7 份符号日志的 184 个通过项、174 个模逆记录的结构和摘要格式、45 组时延统计、离散探针的打包与间距、四条合成路由（仅当本地有对应索引时）、近似递推、4,096 个方向全部两两内积、分块乘法及比特数、同一任务的全部 128 个读上限。模型秩的核验需要相同权重。
- `check_optimum.py` 重新枚举前两次切分，排除所有通信量更低的无负载上限布局。应得评估集 6,760、拟合集 6,721。它会重写 `data/confirmed_placement.json`。
- `replay_cap.py` 只依赖 NumPy 和 NetworkX，重建最大闭包和整数计价不等式，重新枚举 25,941 种可行的重专家分组，并检查证书和最优布局。应得有负载上限时的最优值 19,916。25,026 组由第一层排除，910 组由第二层排除，5 组进入 46 次二分和 51 个叶子。这里的最优性只对固定输入、固定节点和指定协议成立。
- `cap_exact.py --verify` 用生成证书的另一套代码复核以上结论，校验阶段无需重新求解浮点线性规划。两份验证程序都检查可行上界。
- `python code/tiles.py` 和 `python code/approx_examples.py` 可各自重做分块与近似实验。`audit.py` 已包含这两部分的复算，且不覆盖它们的原始记录。

## 同一个函数的 128 种读写约束

`python code/common_task.py` 使用固定种子生成 4,096 个值向量，将读取上限从 1 扫到 128。对每个上限，构造更新矩阵 B 和读取矩阵 C，逐元素核实 CB 等于 127 I + J，再核算总更新量与查询读量。程序另与直接计算全部查询的浮点 softmax 比较，在模 65,536 的整数上核对全部输出，并逐格模拟读上限为 1、2、65、128 的四种输入流。记录见 `data/common_task.json`。

保证针对公开类别、固定访问集合、每格只能根据自身旧值和当前输入更新、每格容纳一个 128 维向量的模型。证明下界不要求更新器线性。不同格能相互传递状态、数值决定地址或物理标量寻址会改变问题。第 23 页的峰值计费按最多读几格和一次最多更新几格计算。第 25 页累计更新按所有时刻加总。第 26 页给出如何随价格选择方案。

## 重新执行 Wolfram Language

本机以 Wolfram 15.0.1 运行。需要授权可用的内核。以下脚本每次启动新的内核，核对通过项名称、总数、报错和进程状态，在 `recheck/` 下生成新日志，保留随包记录。如入口不同，可给脚本传入 `-WolframScript` 和可执行文件路径。

```powershell
.\run_wolfram.ps1
```

也可以分别使用 `wolframscript -file code/verify_batch.wl` 等命令。每份源文件开头说明其变量、计算域和任务条件。

| Wolfram 文件，位于 code/ | 随包日志，位于 data/ | 检查数 | 范围 |
|---|---|---:|---|
| verify_batch.wl | batch_validation.txt | 22 | 概率、Hessian、矩形指数及七乘法 |
| verify_recurrence.wl | rnn_validation.txt | 32 | 状态导数、平衡点、资源数 |
| verify_circuits.wl | circuits_validation.txt | 14 | 循环单元参数导数与门数 |
| verify_scalar_exact.wl | scalar_validation.txt | 33 | 五点递推、逆范数、有理 Bernstein 界 |
| verify_extended.wl | validation.txt | 38 | 高维方向、指数界、私有专家与模环 |
| verify_metrics.wl | metrics_validation.txt | 19 | 读写、流量、比率和量纲 |
| verify_common.wl | common_validation.txt | 26 | 同一任务的割、误差、128 种读上限和价格 |
 
解析函数、超越次数、拓扑、一般性与归约的论证见报告。符号检查针对可计算的恒等式、界和有限枚举。它们没有将本文证明完整形式化，也没有重跑外部 Lean 项目。

## 使用相同本地权重重新生成记录

请在另一份解压副本内操作。下列过程可能覆盖同名 JSON、NPZ、PDF。复现包不含模型权重，不下载文件。输入是脚本内构造的合成编号。`code/read_models.py` 的 `MM` 字典记录精确文件 SHA-256。默认查找本机 Hugging Face 与 Ollama 缓存，也接受以下环境变量指向对应文件。

| 变量 | 预期文件 |
|---|---|
| MARIAN_WEIGHTS | Helsinki-NLP/opus-mt-en-zh 的 model.safetensors，快照 68e1208cb5c05563fa24b83785b660c65ba7b047 |
| QWEN3_WEIGHTS | Qwen3-8B 的同一 GGUF 量化文件 |
| GEMMA4_WEIGHTS | Gemma 4 26B-A4B 的同一 GGUF 量化文件 |

额外依赖在本机为 gguf 0.19.0、safetensors 0.7.0、torch 2.11.0+cu128、transformers 5.2.0。反量化、矩阵秩和路由不依赖推理服务。`read_models.py --verify` 会读取三份文件并比对 SHA-256。修改文件后必须先更新来源和摘要，不能继续沿用本报告数据。GPU 测试需要可用的 CUDA 环境。

```powershell
python code/read_models.py --verify
python code/weights_rank.py
python code/check_queries.py
python code/gemma_router.py
python code/marian_eval.py
python code/packing.py
python code/cuda_decode.py
python code/static_decode.py
```

- `weights_rank.py` 和 `check_queries.py` 核验解码层子矩阵。采用模 65,521 的消元和完整逆乘积检查。日志只保存逆矩阵的哈希，独立验秩需要原文件。这里将解码后的 FP32 参数当成精确二进有理数。
- `gemma_router.py` 重建第一层路由，保存 `routes.npz` 和 `gemma_probe.json`。两个中文样本各 128 条，每条 32 个位置，另有代码模板及单字编号对照。两条中文样本使用同分布合成模板，无真实用户请求。每个位置取 8 个不同专家。实际部署必须用自己的任务路由重新检验。
- `marian_eval.py` 产生网格探针与常规调用计时。`packing.py` 生成可分离子集。另两个脚本分别测量 CUDA Graph 和固定缓存的 CUDA Graph。报告第 22 页使用 `static_graph.json`。输入、设备、每次原始时长、分位数、最大误差都在记录内。相同权重在不同硬件和内核上可能得到不同的舍入网格和时延。
- 最小 16 比特只对报告第 21 页的一个未知词元、指定 32 个输出和固定复算规则成立。它不声称能将一般多轮生成压到 16 比特。

## 从已有路由重新搜索布局

下列步骤按独立实验顺序列出。只复核时使用前述四个 Python 复核程序即可。完整搜索涉及求解器、JIT 编译与大量枚举，较慢。`placement.py` 用拟合轨迹构建评估时的固定均衡方案，`balance_search.py` 给后续有约束的离线搜索提供可行初值。二者用途不同。

```powershell
python code/placement.py
python code/exact_layout.py
python code/check_optimum.py
python code/balance_search.py
python code/cover_paths.py 12 cn_test
python code/cap_partition.py
python code/cap_exact.py
python code/cap_exact.py --verify
python code/replay_cap.py
```

`union_bound.py 0` 与 `cap_bound.py 10` 的单独入口只用于早期的辅助松弛，其类也供后续搜索导入。价格文件、分组表和分支记录相互对应。若换求解器或路由，应全套重建，勿将新旧中间结果混用。报告中的峰均比按专家调用次数计，节点接触次数只按相同位置的不同节点计。两者的分母不同。

## 重建排版

报告正文见 `paper/01.tex` 至 `paper/28.tex`。图表取自公式和随包数据。Windows 上使用 MiKTeX 的 XeLaTeX、fix-cm、geometry、amsmath、amssymb、graphicx、xcolor、booktabs、xeCJK、hyperref，字体为 Microsoft YaHei、Georgia、Arial 和 Consolas。Python 侧本机使用 reportlab 5.1.3、PyMuPDF 1.27.1、pypdf 6.7.5、fontTools 4.51.0。逐页光栅检查另需 Pillow、Poppler 的 pdftoppm。先在根目录安装所需依赖，再执行

```powershell
python build.py
python review_pdf.py
```

重建会在 `tmp/pdfs` 下生成中间文件和缩略图，校验页序、书签、文本边界和链接。PDF 时间戳和字体子集可能使字节摘要变化。`python pack.py` 只收集声明的代码、文稿、复核数据和报告，不收集模型、环境或临时目录。
