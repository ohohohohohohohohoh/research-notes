# 神经网络离计算下界有多远

报告在 `output/pdf/architecture_limits.pdf`。第 2 页讲张量几何和模环，第 3 至 5 页比较在线注意力与循环状态，第 6 页讨论检索与电路，第 7 页分析 MoE，第 8 页给出实际模型的测量方法。各节所用资源不同，请在相同任务和成本单位下比较。

## 复核数学与实验

在此目录打开 PowerShell，运行以下两条命令。验证与实验不依赖模型权重或网络服务。

```powershell
wolframscript -file .\verify.wl
python .\check_stream.py
```

- `verify.wl` 使用 Wolfram Language。运行记录 `verification.txt` 末尾为 `DONE  60 exact checks`。其中一部分是有限规模的实例核验。一般情形的手工证明在报告中。
- `check_stream.py` 依赖 NumPy。它把五点 Nyström 递推的结果与包含当前项的直接 softmax 比较，写入 `stream_results.txt`。已测试 NumPy 1.26.4。不同线性代数库和累加顺序可能影响末位。
- 报告的误差保证基于精确实数。实验中的双精度基准用于数值对照，单精度版本用双精度计算查询系数后再转为单精度。

## 重新排版

修改 `report.tex` 后，在安装了 XeLaTeX、xeCJK、Microsoft YaHei、Georgia、Arial 的 Windows 上运行以下命令。排版依赖与符号验证相互独立。

```powershell
python -m pip install reportlab pymupdf
python .\build.py
```

构建脚本用 ReportLab 绘制图表和页面框架，用 XeLaTeX 排数学正文并用 PyMuPDF 合成，临时文件放在 `tmp/pdfs`。编译后若更改了实验数据，还需同步报告内手工排版的数字。
