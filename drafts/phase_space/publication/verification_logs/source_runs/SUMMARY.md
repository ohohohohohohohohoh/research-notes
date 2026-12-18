# 原始脚本复跑

## 范围与环境

2026 年 12 月 2 日，使用 Windows 11、Wolfram Language 15.0.1、Python 3.12.7、NumPy 1.26.4、SciPy 1.13.1 和 PyTorch 2.11.0+cu128 复跑原目录的 10 个 `.wl` 和 9 个 `.py`。PyTorch 的两个搜索脚本使用 NVIDIA GeForce RTX 4060 Laptop GPU。扩展复跑包含重复根证书 `--extended`、原始压缩态端点 `--endpoints` 及逸出积分 `--quadrature`。

22 次运行均正常退出，标准错误均为空。10 个 Mathematica 脚本共报告 243 组通过。

每次运行均将脚本和输入资源原样复制到 `publication` 内的独立临时目录，使用有限墙钟预算。运行结束后删除临时目录，保留原始输出、命令、墙钟耗时、退出码和生成的端点文件。Python 设置 `PYTHONOPTIMIZE=0` 以启用原脚本的 `assert`，并将 OpenBLAS、OpenMP 和 MKL 的线程数设置为 2。Wolfram 脚本串行运行。原始输入 SHA-256、软件版本和环境参数见 [环境记录](environment.json)。

以下各表的链接指向原始标准输出。同名前缀的 `.stderr.txt` 保留标准错误，`.json` 保留完整命令、运行状态和时间。`OK` 表示程序退出码为 0。`FAIL` 表示程序失败或约定产物缺失，`TIMEOUT` 表示达到墙钟预算，`NOT_RUN` 表示无法启动。

## Mathematica 符号核验

| 原始脚本和日志 | 状态 | 耗时 / 预算（秒） | 输出中的通过组数 | 核验范围 |
|---|---|---:|---:|---|
| [verify.wl](verify.wl.stdout.txt) | OK | 7.250 / 180 | 26 | Laguerre 四阶矩、Rice 系数与 Wallis 极限、猫态见证量 |
| [global_half.wl](global_half.wl.stdout.txt) | OK | 8.391 / 180 | 20 | 全局上界的雅可比、傅里叶级数系数与高斯因子 |
| [coherent_uniform.wl](coherent_uniform.wl.stdout.txt) | OK | 2.391 / 180 | 19 | 单模 Green 核、曲率、径向矩及严格间隙 |
| [coherent_multimode.wl](coherent_multimode.wl.stdout.txt) | OK | 6.515 / 180 | 22 | 多模切片、Green 核、同次矩及相干单形 |
| [coherent_cutoff.wl](coherent_cutoff.wl.stdout.txt) | OK | 6.266 / 180 | 27 | Fock 截断展开、尾矩、相干构造及曲率比较 |
| [loss_cutoff.wl](loss_cutoff.wl.stdout.txt) | OK | 5.390 / 180 | 24 | 损耗核、径向矩、截断尺度及 Mellin 积分 |
| [loss_output.wl](loss_output.wl.stdout.txt) | OK | 5.141 / 180 | 20 | 光子生成函数、Orlicz 比较及输出阈值 |
| [escape_variation.wl](escape_variation.wl.stdout.txt) | OK | 6.531 / 180 | 20 | Mellin 与角积分、交叉核、径向极限和多尺度预算 |
| [photon_variation.wl](photon_variation.wl.stdout.txt) | OK | 7.437 / 180 | 21 | 单光子变分、严格见证量、径向奇偶权及平方尖峰 |
| [midpoint.wl](midpoint.wl.stdout.txt) | OK | 6.969 / 300 | 44 | 中点恒等式、Laguerre、二次式尾界、Rice 和压缩态系数 |

组数按脚本成功行计。一组可能包含多个有限索引或标量。核验覆盖程序中列出的恒等式、比较和指定参数域。正文里的全称论证、极限交换及紧性使用各自的数学前提与论证。

## 中点整数区间证书

| 检查和日志 | 状态 | 耗时 / 预算（秒） | 输出与适用范围 |
|---|---|---:|---|
| [midpoint_certificate.py 默认](midpoint_certificate.py.stdout.txt) | OK | 2.328 / 90 | 重根族 $P(z)=(z-a)^n$ 的偶数阶 $2,4,\ldots,40$。853 个有限 Poisson 指标及对应的 20 条尾界通过。最大报出上界为 0.728990，脚本以有理数断言最大值小于 $73/100$。 |
| [midpoint_certificate.py --extended](midpoint_certificate.extended.stdout.txt) | OK | 53.734 / 90 | 整数阶 $2$ 至 $64$ 的扩展代码模式，通过 4183 个主有限指标及尾界。阶数 3、5 执行单列的双 Poisson 比较。扩展值按原脚本的相应分支判读。 |
| [midpoint_quadratic.py](midpoint_quadratic.py.stdout.txt) | OK | 1.546 / 90 | 对首一中心二次式 $P(z)=z^2-b$，相位旋转后 $0\le b\le14$ 的全部 896 个闭区间通过，报告的加性余量严格超过 0.385。$b\ge14$ 的补充半直线比较在 `midpoint.wl` 内。 |

重复根程序用 SciPy 提议 Laguerre 零点括区，以整数符号和括区分离性验证根，再用整数或有理数作积分和尾界比较。中心二次式程序使用 64 位整数和容量断言，结合高斯质量与角端点的外向取整。在各自公式推导成立的范围内，这些是连续参数的离散区间证书。正多边形脚本使用浮点积分，记录见下节。

## 其他有理区间与数值诊断

| 检查和日志 | 状态 | 耗时 / 预算（秒） | 判读 |
|---|---|---:|---|
| [coherent_uniform_check.py](coherent_uniform_check.py.stdout.txt) | OK | 0.438 / 90 | 有理数夹逼给出 $0.63661977<2/\pi<0.63661978$、$0.74654<R_1<0.74655$ 和间隙大于 0.1099。临界值两种表示的绝对差约 $4.9\times10^{-10}$，来自浮点积分。 |
| [escape_check.py](escape_check.py.stdout.txt) | OK | 1.594 / 90 | 默认模式复跑有理端点和整根夹逼。包含真空环、分离高斯包、多尺度间隙、非对称环带及 $\beta=3/4,L=10^6$ 的有限参数见证。 |
| [escape_check.py --quadrature](escape_check.quadrature.stdout.txt) | OK | 31.906 / 120 | 有理数检查通过后，对 3 个 $\beta$ 和 3 个 $L$ 计算有限尺度交叉项的双网格浮点积分。 |
| [midpoint_polygon.py](midpoint_polygon.py.stdout.txt) | OK | 1.609 / 90 | 有限 $(d,b)$ 网格及自适应浮点积分。粗、细网格最大值约为 0.72943 和 0.72936。 |
| [half_order_search.py](half_order_search.py.stdout.txt) | OK | 6.547 / 240 | 原默认 240 步、有限 Hermite 空间和 FFT 网格；末步的批内最大比值约为 0.99807060。 |
| [squeeze_seeds.py --output generated_endpoints.npz](squeeze_seeds.py.stdout.txt) | OK | 10.312 / 240 | 原默认 340 步，并生成原始压缩态端点副本。搜索使用浮点优化。 |
| [squeeze_orbits.py 默认](squeeze_orbits.py.stdout.txt) | OK | 3.734 / 180 | 猫态、三次相位和非对称 Fock 种子的浮点 STFT 与数值优化。 |
| [squeeze_orbits.py --endpoints squeeze_endpoints.npz](squeeze_orbits.endpoints.stdout.txt) | OK | 2.578 / 180 | 使用原始 NPZ 复评 3、5、7 阶端点。细网格比值约为 0.74639277、0.74632777 和 0.74622070。 |
| [structured_far.py](structured_far.py.stdout.txt) | OK | 21.437 / 300 | 梳状、环状、Kerr 及平方族的分组有限搜索。各组再作细网格浮点复评。 |

浮点积分和搜索只提供所列样本、网格或某次优化的诊断。它们不能控制整个连续参数域或所有态的上确界。

本次生成的 [压缩态端点](generated_endpoints.npz) 与原始 `squeeze_endpoints.npz` 逐字节一致，SHA-256 为 `52814dc8c07c183479b28aec861e1200e4b5713427fb6894d92d626e1a186cbe`。两个 NPZ 的 9 个数组逐元素一致。哈希与生成命令见 [生成记录](squeeze_seeds.py.json)。

## 复跑命令

从包含 `wigner_husimi` 和 `publication` 的工作目录运行。若原始档案位置不同，用 `--source` 指向包含 19 个脚本及 `squeeze_endpoints.npz` 的目录。示例把复跑输出写入单独的 `replay` 目录。完整的日志布局和每个入口的时间预算见 [复跑器](../../reproducibility/rerun_sources.py)。

```powershell
python publication/reproducibility/rerun_sources.py --source wigner_husimi --logs publication/verification_logs/replay
```

仅复跑中点符号核验和两项默认区间证书时，可用以下命令。WolframScript 在非默认位置时可用 `--wolfram` 指定完整路径。若运行速度不同，可用 `--timeout-scale` 按比例调整预算。

```powershell
python publication/reproducibility/rerun_sources.py --source wigner_husimi --logs publication/verification_logs/replay_midpoint --only midpoint.wl midpoint_certificate.py midpoint_quadratic.py
```
