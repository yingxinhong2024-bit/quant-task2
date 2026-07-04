# Quant Task02 — 中际旭创(300308.SZ) 技术指标分析

## 项目文件

| 文件 | 说明 |
|------|------|
| `300308_技术指标分析.ipynb` | Jupyter Notebook：数据诊断 + RSI/MACD/布林带/ATR 计算与可视化 |
| `300308_交互式技术指标工具.html` | 交互式工具：可调节参数，动态重绘四个指标（前复权） |
| `SPEC.md` | 任务规格文件 |
| `generate_notebook.py` | Notebook 生成脚本 |
| `generate_tool.py` | HTML 工具生成脚本 |

## 技术指标

- **RSI (14)** — **MACD (12/26/9)** — **布林带 (20, 2σ)** — **ATR (14)**
- 纯 pandas/numpy/JavaScript 实现，不依赖 TA-Lib

## 数据来源

- 日线数据: Tushare Pro `daily` 接口
- 复权因子: Tushare Pro `adj_factor` 接口
- 前复权价格用于交互式工具

> 数据区间: 2025-07-04 ~ 2026-07-03 · 242 交易日
> 仅供参考，不构成投资建议
