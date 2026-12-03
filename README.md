# Cluster Analysis · DBSCAN 聚类分析

<p>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="NumPy" src="https://img.shields.io/badge/NumPy-%E2%89%A5%201.20-013243?logo=numpy&logoColor=white">
  <img alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-%E2%89%A5%203.5-11557C?logo=matplotlib&logoColor=white">
  <img alt="Platform Windows" src="https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows&logoColor=white">
  <img alt="License MIT" src="https://img.shields.io/badge/License-MIT-yellow">
</p>

一个基于 Python 的 DBSCAN 聚类教学项目：从零实现算法核心，不需要 scikit-learn；提供交互式命令行界面，可加载二维数据集、调整参数、观察聚类统计，并通过 matplotlib 直观展示聚类与噪声点。

## 目录

- [项目简介](#项目简介)
- [功能特性](#功能特性)
- [结果预览](#结果预览)
- [项目结构](#项目结构)
- [环境要求](#环境要求)
- [安装](#安装)
- [快速开始](#快速开始)
- [使用说明](#使用说明)
- [数据格式](#数据格式)
- [作为库调用](#作为库调用)
- [算法原理](#算法原理)
- [结果示例](#结果示例)
- [参数调优](#参数调优)
- [常见问题](#常见问题)
- [路线图](#路线图)
- [贡献](#贡献)
- [许可](#许可)

## 项目简介

DBSCAN（Density-Based Spatial Clustering of Applications with Noise）是一种经典的基于密度的聚类算法，能够发现任意形状的簇，并自动将低密度区域的点识别为噪声。本项目以教学和实验为目的，完整实现了该算法，并封装成开箱即用的命令行工具，适合用于：

- 学习 DBSCAN 的原理与实现细节；
- 在二维数据上快速实验不同参数对聚类结果的影响；
- 作为课程作业 / 聚类算法的实验基线。

项目已完成核心功能并持续维护，欢迎通过 Issue 反馈问题或提出改进建议。

## 功能特性

- **纯手工实现**：不依赖 scikit-learn，仅用 NumPy 完成距离计算与簇扩展，代码清晰、易于阅读。
- **交互式工作流**：加载数据 → 设置参数 → 运行聚类 → 查看统计 → 绘制结果，全部在一个终端菜单内完成。
- **噪声识别**：不属于任何簇的点标记为 `-1`，与正常簇点区分展示。
- **灵活的数据输入**：纯文本格式，支持空行与 `#` 注释，替换 `data.txt` 即可使用自己的数据。
- **可视化**：每个簇使用独立颜色，噪声点以黑色 `×` 标注，自动生成图例。
- **可复用**：`cluster.py` 中的 `DBSCAN` 类可以直接作为库导入，用于其他脚本。

## 结果预览

使用示例数据、默认参数 `eps=0.8, min_samples=5` 的聚类结果：

<p align="center">
  <img src="docs/sample_result.png" alt="DBSCAN 聚类结果：4 个彩色簇与黑色噪声点" width="680">
</p>

## 项目结构

```
Cluster Analysis/
├── main.py          # 程序入口：交互式命令行菜单
├── cluster.py       # DBSCAN 算法核心实现（NumPy）
├── visualize.py     # 聚类结果可视化（matplotlib），可单独运行演示
├── data.txt         # 示例数据集：300 个二维点（4 个簇 + 噪声）
├── README.md        # 项目说明（本文件）
├── LICENSE          # MIT 开源许可证
├── report.md        # 课程项目报告
├── docs/
│   └── sample_result.png  # README 使用的聚类结果图
└── .gitignore
```

## 环境要求

| 依赖 | 版本要求 | 说明 |
| ---- | -------- | ---- |
| Python | 3.10+ | 已在 Python 3.13.7 上验证 |
| NumPy | ≥ 1.20 | 距离计算与数组操作 |
| Matplotlib | ≥ 3.5 | 结果绘图 |
| 操作系统 | Windows | 依赖 `msvcrt` 实现按键等待，详见[常见问题](#常见问题) |

## 安装

1. 克隆仓库：

```bash
git clone https://github.com/Julien0327/cluster-analysis.git
cd cluster-analysis
```

2. 安装依赖：

```bash
pip install numpy matplotlib
```

> 建议使用虚拟环境（`python -m venv .venv`）以隔离依赖。

## 快速开始

```bash
python main.py
```

启动后进入主菜单：

```
====== Clustering Analysis System ======
1. Load data
2. Set clustering parameters
3. Run clustering
4. Show clustering results
5. Plot clustering
0. Exit
```

最简流程：输入 `1` 加载数据 → 输入 `3` 运行聚类 → 输入 `4` 查看统计 → 输入 `5` 绘图。直接使用默认参数即可复现[结果预览](#结果预览)中的效果。

## 使用说明

| 选项 | 功能 | 说明 |
| ---- | ---- | ---- |
| `1` | 加载数据 | 读取脚本同目录下的 `data.txt`，终端显示成功加载的点数 |
| `2` | 设置参数 | 输入 `eps`（邻域半径，默认 `0.8`）与 `min_samples`（密度阈值，默认 `5`）；直接回车保留当前值 |
| `3` | 运行聚类 | 使用当前数据和参数执行 DBSCAN |
| `4` | 查看结果 | 输出簇的数量，以及每个簇 / 噪声点的点数 |
| `5` | 绘制结果 | 弹出 matplotlib 窗口显示聚类散点图 |
| `0` | 退出 | 结束程序 |

使用约束：

- 必须先加载数据（`1`）才能运行聚类（`3`）；
- 必须先完成聚类（`3`）才能查看结果（`4`）或绘图（`5`）；
- 修改参数后需要重新运行（`3`），结果才会更新；
- 所有相对路径基于脚本所在目录，可在任意工作目录下启动。

### 单独运行可视化演示

`visualize.py` 内置一组小样本，可直接运行以检查绘图环境是否正常：

```bash
python visualize.py
```

## 数据格式

`data.txt` 为纯文本文件，每行一个二维点，字段之间使用空白分隔：

```
# Generated dataset: total=300; clusters=4; noise=30 (10.00%)
# Each line: x y
4.842407 4.769029
3.848425 7.145889
9.102628 0.858253
8.735560 1.154658
```

解析规则：

- 每行格式为 `x y`，两个字段均需可转换为浮点数；
- 以 `#` 开头的行视为注释，空行会被跳过；
- 无法解析（如列数不足）的行会被自动忽略；
- 数据文件固定为项目根目录下的 `data.txt`，替换内容即可使用自定义数据。

## 作为库调用

`cluster.py` 不依赖命令行界面，可直接导入使用：

```python
from cluster import DBSCAN

X = [[0, 0], [0.1, 0.1], [5, 5], [5.1, 5.0], [10, 10]]

labels = DBSCAN(eps=0.5, min_samples=2).fit(X)
print(labels)  # [0, 0, 1, 1, -1]
```

- `DBSCAN(eps=0.5, min_samples=5)`：构造聚类器；
- `.fit(X)`：接受二维数组 / 列表（`n_samples × n_features`），返回每个点的簇标签列表；
- 标签 `-1` 表示噪声，其余非负整数表示簇编号。

## 算法原理

DBSCAN 通过“密度可达”关系把高密度区域连成簇，并把孤立点归为噪声。

**核心定义**

| 概念 | 含义 |
| ---- | ---- |
| `eps` (ε) | 邻域半径，两点距离不超过 ε 即互为邻居 |
| `min_samples` | 成为核心点所需的邻域最少点数（包含该点自身） |
| 核心点 | 邻域内点数 ≥ `min_samples` 的点 |
| 边界点 | 非核心点，但位于某个核心点的邻域内 |
| 噪声点 | 既不是核心点、也不在任何核心点邻域内的点，标签为 `-1` |

**算法流程**

```
对每个未访问点 p：
    标记 p 为已访问
    N ← p 的 ε 邻域
    若 |N| < min_samples：
        p 暂标记为噪声
    否则：
        新建簇 C，将 N 中所有点加入 C
        对 C 中每个点 q：
            若 q 未被访问：
                标记 q 为已访问
                M ← q 的 ε 邻域
                若 |M| ≥ min_samples：
                    将 M 中未归簇的点并入 C
        将暂标记为噪声但落入 C 的点改判为 C
重复直至所有点被访问
返回每个点的簇标签（-1 为噪声）
```

**复杂度**

当前实现通过逐点计算全量距离（`O(n)` 每次查询）完成邻域搜索，整体时间复杂度为 `O(n²)`，空间复杂度为 `O(n)`。对数百到数千点的教学数据集足够使用；更大规模数据建议使用空间索引加速（见[路线图](#路线图)）。

## 结果示例

在示例数据（300 点，4 个簇 + 10% 噪声）上以默认参数 `eps=0.8, min_samples=5` 运行，得到：

```
Number of clusters (excluding noise): 4
Noise: 23 points
Cluster 0: 81 points
Cluster 1: 22 points
Cluster 2: 54 points
Cluster 3: 120 points
```

可以看到算法正确识别出 4 个密度簇，并将分布在低密度区域的离群点标记为噪声。修改 `eps` 或 `min_samples` 会显著改变簇的划分与噪声数量，可用于观察密度聚类对参数的敏感性。

## 参数调优

| 参数 | 调大 | 调小 |
| ---- | ---- | ---- |
| `eps` | 更多点被纳入邻域，小簇可能合并，噪声减少 | 簇容易被打散，噪声增多，可能过度碎片化 |
| `min_samples` | 对密度要求更严格，簇更紧凑，噪声增多 | 轻微离群点也可能成簇，噪声减少，簇可能膨胀 |

实践经验：

- 先固定 `min_samples`，从小到大扫描 `eps`，找到聚类结果稳定的区间；
- 对二维数据，可以从 `min_samples ≈ 4~10` 开始尝试；
- 可用 k-距离图（每个点到第 k 近邻的距离排序曲线）辅助选择 `eps` 的拐点。

## 常见问题

**Q：在 Linux / macOS 上运行报 `ModuleNotFoundError: No module named 'msvcrt'`？**

项目目前仅支持 Windows：`main.py` 与 `visualize.py` 顶部直接 `import msvcrt`，用于实现“按任意键继续”。如需跨平台运行，可将 `msvcrt.getch()` 替换为 `input()`，或对 `msvcrt` 的导入做平台判断。

**Q：运行后没有弹出绘图窗口？**

请确认 matplotlib 使用的是交互式后端（如 TkAgg、QtAgg）。若环境中设置了 `MPLBACKEND=Agg`（常见于服务器或无图形界面环境），`plt.show()` 将不会显示窗口。

**Q：提示找不到 `data.txt`？**

`main.py` 固定从脚本所在目录读取 `data.txt`。请确保文件与 `main.py` 位于同一目录，或在 `main.py` 中修改 `data_path`。

**Q：修改了 `data.txt` 但没有生效？**

程序在启动后于选项 `1` 时读取文件；修改数据后需重新选择 `1` 加载，再重新运行 `3`。

**Q：`from cluster import DBSCAN` 报错找不到模块？**

请在项目根目录下运行脚本，或将项目目录加入 `sys.path` / `PYTHONPATH`。

## 路线图

- [ ] 使用 KD-Tree / Ball-Tree 加速邻域查询，将复杂度从 `O(n²)` 降低到近似 `O(n log n)`；
- [ ] 支持高维数据，并提供 PCA / t-SNE 降维可视化；
- [ ] 增加 k-距离图与网格搜索，辅助自动选择 `eps` 与 `min_samples`；
- [ ] 移除 `msvcrt` 依赖，实现 Windows / Linux / macOS 跨平台运行；
- [ ] 增加单元测试与 GitHub Actions 持续集成；
- [ ] 支持通过命令行参数（`argparse`）非交互式运行，便于批量实验。

## 贡献

欢迎提交 Issue 报告问题或讨论改进方向。如需贡献代码：

1. Fork 本仓库并创建特性分支（`git checkout -b feature/your-feature`）；
2. 保持代码风格与现有实现一致，并附上必要的说明；
3. 提交 Pull Request，描述改动内容与验证方式。

## 许可

本项目基于 [MIT License](LICENSE) 开源，可自由使用、修改与分发，使用时请保留原始版权声明。
