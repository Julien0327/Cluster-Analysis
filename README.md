# Cluster Analysis · DBSCAN 聚类分析

一个基于 Python 的教学型 DBSCAN 聚类项目：纯手写算法实现，提供交互式命令行菜单，可加载二维数据、调整参数、查看聚类统计并用 matplotlib 可视化结果。

## 特性

- **从零实现的 DBSCAN**：不依赖 scikit-learn，仅使用 NumPy 完成基于密度的聚类，自动识别噪声点。
- **交互式菜单**：一个终端界面完成加载数据 → 设置参数 → 聚类 → 查看结果 → 绘图的全流程。
- **中文友好的数据格式**：文本数据文件，支持空行与 `#` 注释行，便于自行增删数据。
- **结果可视化**：不同簇使用不同颜色，噪声点以黑色 `x` 标记。

## 项目结构

```
Cluster Analysis/
├── main.py        # 主程序：交互式菜单入口
├── cluster.py     # DBSCAN 算法核心实现
├── visualize.py   # 聚类结果绘图（matplotlib），也可单独运行做演示
├── data.txt       # 示例数据集（300 个二维点，4 个簇 + 30 个噪声点）
└── report.md      # 课程项目报告
```

## 环境要求

- Python 3.x（在 Python 3.13 上验证）
- NumPy
- Matplotlib

> 注意：`main.py` 与 `visualize.py` 在文件顶部直接 `import msvcrt`，因此**目前仅支持 Windows**。在 Linux/macOS 上使用需要将按键等待逻辑替换为 `input()`。

## 安装

```bash
pip install numpy matplotlib
```

无需其他依赖。

## 使用方法

在项目目录下运行：

```bash
python main.py
```

启动后会出现如下菜单：

```
====== Clustering Analysis System ======
1. Load data
2. Set clustering parameters
3. Run clustering
4. Show clustering results
5. Plot clustering
0. Exit
```

| 选项 | 说明 |
| ---- | ---- |
| `1` | 加载脚本同目录下的 `data.txt`，终端显示加载到的点数 |
| `2` | 设置 `eps`（邻域半径，默认 `0.8`）与 `min_samples`（密度阈值，默认 `5`），直接回车保留当前值 |
| `3` | 使用当前数据与参数运行 DBSCAN |
| `4` | 在终端输出簇的数量以及每个簇/噪声的点数 |
| `5` | 弹出 matplotlib 窗口显示聚类结果 |
| `0` | 退出程序 |

注意事项：

- 必须先加载数据（`1`）才能运行聚类；必须先聚类（`3`）才能查看结果或绘图。
- 每次修改参数后需重新运行 `3`，结果才会更新。

### 单独演示绘图

```bash
python visualize.py
```

会在内置的小样本上绘制聚类图并等待按键，用于快速检查绘图功能。

## 数据格式

`data.txt` 每行一个点，使用空白分隔的 `x y` 两个坐标：

```
# Generated dataset: total=300; clusters=4; noise=30 (10.00%)
4.842407 4.769029
3.848425 7.145889
9.102628 0.858253
```

- 以 `#` 开头的行与空行会被忽略。
- 无法解析为两个浮点数的行会被跳过。
- 数据文件路径固定为脚本所在目录下的 `data.txt`；替换内容即可使用自己的数据。

## 算法说明

DBSCAN（Density-Based Spatial Clustering of Applications with Noise）是一种基于密度的聚类算法，能够发现任意形状的簇，并把低密度区域的点标记为噪声。

核心定义：

- **eps（ε）**：邻域半径，两点距离不超过 ε 即互为邻居。
- **min_samples**：核心点所需的邻域最少点数（包含该点本身）。
- **核心点**：邻域内点数 ≥ `min_samples` 的点。
- **噪声**：不属于任何核心点邻域内的点，标签为 `-1`。

`cluster.py` 中的实现流程：

1. 遍历每个未访问点 `p`，标记为已访问并查询其 ε 邻域。
2. 若邻域点数 < `min_samples`，先标记为噪声（后续可能被其他簇吸收）。
3. 否则新建一个簇，以该点邻域为种子，通过密度可达关系不断扩展，把邻域点数满足条件的点加入队列，直到簇无法继续增长。
4. 重复直到所有点被访问，返回每个点的簇标签（`-1` 表示噪声）。

## 参数建议

示例数据包含 4 个彼此分离的簇及 10% 的噪声，默认参数 `eps=0.8, min_samples=5` 可以得到较好的结果。实际调参时：

- **eps 过小**：簇被拆散，大量点被判为噪声。
- **eps 过大**：不同簇可能被合并。
- **min_samples 过大**：核心点不足，簇碎片化、噪声增多。
- **min_samples 过小**：轻微离群的点也可能形成簇。

## 可能的扩展

- 使用 KD-Tree / Ball-Tree 加速邻域查询，降低在大数据量下的 O(n²) 开销。
- 支持高维数据，并引入 PCA / t-SNE 以便可视化。
- 添加 k-距离图或网格搜索，辅助自动选择 `eps` 与 `min_samples`。
- 替换 `msvcrt` 的按键逻辑，实现跨平台运行。

## 许可

本项目为课程/学习用途的示例代码，可自由修改与使用。
