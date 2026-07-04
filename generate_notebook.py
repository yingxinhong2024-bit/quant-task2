#!/usr/bin/env python3
"""生成中际旭创(300308.SZ) 技术指标分析 Jupyter Notebook"""

import nbformat as nbf
import os

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {
        "name": "python",
        "version": "3.12.0"
    }
}

cells = []

def add_md(source):
    cells.append(nbf.v4.new_markdown_cell(source))

def add_code(source):
    cells.append(nbf.v4.new_code_cell(source))

# ============================================================
# Section 0: 环境准备
# ============================================================
add_md("""# 中际旭创 (300308.SZ) 技术指标分析

---
**数据区间**: 2025-07-04 ~ 2026-07-03 | **交易日**: 242 | **数据来源**: Tushare Pro
""")

add_md("## 0. 环境准备与导入")

add_code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ===== 中文字体配置 =====
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'PingFang SC', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 120
sns.set_style("whitegrid")

print("环境准备完成 ✓")
print(f"pandas: {pd.__version__}")
print(f"numpy:  {np.__version__}")
""")

# ============================================================
# Section 1: 数据加载
# ============================================================
add_md("## 1. 数据加载与预处理")

add_code("""# 读取CSV
csv_path = "../output/300308_中际旭创_日线.csv"
df = pd.read_csv(csv_path, encoding='utf-8-sig')

# 删除全空的 ts_code 列
if 'ts_code' in df.columns and df['ts_code'].isna().all():
    df = df.drop(columns=['ts_code'])

# 日期解析
df['trade_date'] = pd.to_datetime(df['trade_date'].astype(str), format='%Y%m%d')
df = df.sort_values('trade_date').reset_index(drop=True)
df = df.set_index('trade_date')

print(f"数据形状: {df.shape}")
print(f"日期区间: {df.index.min().strftime('%Y-%m-%d')} ~ {df.index.max().strftime('%Y-%m-%d')}")
print(f"\\n列名: {list(df.columns)}")
print(f"\\n前5行:")
display(df.head())
print(f"\\n后5行:")
display(df.tail())
""")

# ============================================================
# Section 2: 数据诊断
# ============================================================
add_md("## 2. 数据诊断分析")

add_md("### 2.1 缺失值检查")

add_code("""# 缺失值统计
missing_stats = pd.DataFrame({
    '缺失数量': df.isna().sum(),
    '缺失占比(%)': (df.isna().sum() / len(df) * 100).round(2)
})
print("=== 缺失值统计 ===")
display(missing_stats)

# 检查是否存在零值异常（OHLC 和 vol 不应为零）
print("\\n=== 零值异常检测 ===")
for col in ['open', 'high', 'low', 'close', 'vol']:
    zero_count = (df[col] == 0).sum()
    if zero_count > 0:
        print(f"⚠ {col}: {zero_count} 个零值")
    else:
        print(f"✓ {col}: 无零值")
""")

add_code("""# 缺失值热力图
fig, ax = plt.subplots(figsize=(12, 4))
sns.heatmap(df.isna().transpose(), cbar=False, cmap='Reds', ax=ax,
            yticklabels=list(df.columns))
ax.set_title('缺失值热力图', fontsize=14, fontweight='bold')
ax.set_xlabel('交易日期')
plt.tight_layout()
plt.show()
""")

add_md("### 2.2 描述性统计")

add_code("""# 基础描述性统计
desc = df.describe().T
desc['range'] = desc['max'] - desc['min']   # 极差
desc['skew'] = df.skew(numeric_only=True).round(4)    # 偏度
desc['kurtosis'] = df.kurtosis(numeric_only=True).round(4)  # 峰度

display(desc.style
        .background_gradient(cmap='Blues', subset=['mean', 'std'])
        .format("{:.2f}", subset=['mean', 'std', 'min', '50%', 'max', 'range'])
        .format("{:.4f}", subset=['skew', 'kurtosis']))

print(f"\\n=== 关键统计洞察 ===")
print(f"• 收盘价均值: ¥{df['close'].mean():.2f}，标准差: ¥{df['close'].std():.2f}")
print(f"• 收盘价偏度: {df['close'].skew():.2f} (正偏=右偏，长尾在右侧)")
print(f"• 收盘价峰度: {df['close'].kurtosis():.2f} (>0 表示厚尾分布)")
print(f"• 日均成交量: {df['vol'].mean()/10000:.1f} 万手")
print(f"• 日均成交额: {df['amount'].mean()/10000:.1f} 万元")
""")

add_code("""# 各列分布直方图
price_cols = ['open', 'high', 'low', 'close']
other_cols = ['vol', 'amount', 'pct_chg']

fig, axes = plt.subplots(2, 4, figsize=(16, 8))
axes = axes.flatten()

for i, col in enumerate(price_cols + other_cols[:3]):
    ax = axes[i]
    data = df[col].dropna()
    ax.hist(data, bins=50, color='#3498db', edgecolor='white', alpha=0.8)
    ax.axvline(data.mean(), color='red', linestyle='--', linewidth=1.5, label=f'均值={data.mean():.1f}')
    ax.axvline(data.median(), color='green', linestyle='--', linewidth=1.5, label=f'中位数={data.median():.1f}')
    ax.set_title(col, fontweight='bold')
    ax.legend(fontsize=7)

axes[7].set_visible(False)  # 隐藏最后一个空图
fig.suptitle('各指标分布直方图', fontsize=16, fontweight='bold', y=1.01)
plt.tight_layout()
plt.show()
""")

add_md("### 2.3 数据完整性校验")

add_code("""# OHLC 逻辑校验
integrity_checks = pd.DataFrame({
    '检查项': [
        'high >= low',
        'high >= open',
        'high >= close',
        'low <= open',
        'low <= close',
        'change = close - pre_close',
        'pct_chg = change/pre_close*100'
    ],
    '通过': [
        (df['high'] >= df['low']).all(),
        (df['high'] >= df['open']).all(),
        (df['high'] >= df['close']).all(),
        (df['low'] <= df['open']).all(),
        (df['low'] <= df['close']).all(),
        np.allclose(df['change'], df['close'] - df['pre_close'], atol=0.01),
        np.allclose(df['pct_chg'], df['change'] / df['pre_close'] * 100, atol=0.1)
    ]
})
integrity_checks['状态'] = integrity_checks['通过'].map({True: '✓ 通过', False: '✗ 失败'})
display(integrity_checks[['检查项', '状态']])
""")

add_code("""# 检查交易日间隔
from datetime import timedelta

date_diff = df.index.to_series().diff().dropna()
abnormal_gaps = date_diff[date_diff > timedelta(days=5)]

print(f"总交易天数: {len(df)}")
print(f"自然日跨度: {(df.index.max() - df.index.min()).days} 天")
print(f"平均交易间隔: {date_diff.mean().days:.1f} 天")
if len(abnormal_gaps) > 0:
    print(f"\\n⚠ 发现 {len(abnormal_gaps)} 个异常间隔 (>5天):")
    for date, gap in abnormal_gaps.items():
        print(f"  {date.strftime('%Y-%m-%d')}: 间隔 {gap.days} 天")
""")

add_md("### 2.4 异常值检测 (Z-Score)")

add_code("""# Z-Score 异常检测
z_scores = {}
outlier_summary = []

for col in ['close', 'vol', 'pct_chg']:
    z = np.abs((df[col] - df[col].mean()) / df[col].std())
    z_scores[col] = z
    outliers = z[z > 3]
    outlier_summary.append({
        '指标': col,
        '异常值数量': len(outliers),
        '异常值占比(%)': round(len(outliers) / len(df) * 100, 2),
        '最大Z-score': round(z.max(), 2)
    })

outlier_df = pd.DataFrame(outlier_summary)
display(outlier_df)

# 可视化 Z-score
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for i, col in enumerate(['close', 'vol', 'pct_chg']):
    ax = axes[i]
    ax.plot(df.index, z_scores[col], alpha=0.7, linewidth=0.5, color='#3498db')
    ax.axhline(y=3, color='red', linestyle='--', linewidth=1, label='Z=3 阈值')
    ax.fill_between(df.index, 3, z_scores[col].max(), alpha=0.1, color='red')
    ax.set_title(f'{col} Z-Score', fontweight='bold')
    ax.legend(fontsize=8)
plt.suptitle('Z-Score 异常值检测', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()
""")

# ============================================================
# Section 3: 技术指标计算
# ============================================================
add_md("## 3. 核心技术指标计算")

add_md("### 3.1 RSI — 相对强弱指标 (14日)")

add_code("""# ===== RSI 手动计算 =====
def compute_rsi(series, period=14):
    \"\"\"Wilder's RSI 计算\"\"\"
    delta = series.diff()
    gain = delta.clip(lower=0).values
    loss = (-delta.clip(upper=0)).values
    n = len(series)
    
    # Wilder 平滑: 首次用 SMA, 后续用 EMA
    avg_gain = np.full(n, np.nan)
    avg_loss = np.full(n, np.nan)
    
    # 首个有效值用简单平均
    avg_gain[period] = gain[1:period+1].mean()
    avg_loss[period] = loss[1:period+1].mean()
    
    for i in range(period+1, n):
        avg_gain[i] = (avg_gain[i-1] * (period-1) + gain[i]) / period
        avg_loss[i] = (avg_loss[i-1] * (period-1) + loss[i]) / period
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return pd.Series(rsi, index=series.index)

df['RSI'] = compute_rsi(df['close'], period=14)

print("RSI 计算完成")
print(f"RSI 最新值: {df['RSI'].iloc[-1]:.2f}")
print(f"RSI 均值:   {df['RSI'].mean():.2f}")
print(f"RSI 最大值: {df['RSI'].max():.2f}")
print(f"RSI 最小值: {df['RSI'].min():.2f}")
""")

add_md("### 3.2 MACD — 指数平滑异同移动平均线 (12/26/9)")

add_code("""# ===== MACD 手动计算 =====
def compute_macd(series, fast=12, slow=26, signal=9):
    \"\"\"MACD 计算\"\"\"
    ema_fast = series.ewm(span=fast, adjust=False).mean()
    ema_slow = series.ewm(span=slow, adjust=False).mean()
    dif = ema_fast - ema_slow
    dea = dif.ewm(span=signal, adjust=False).mean()
    macd_bar = 2 * (dif - dea)  # MACD 柱
    return dif, dea, macd_bar

df['DIF'], df['DEA'], df['MACD'] = compute_macd(df['close'])

# 金叉/死叉判断
df['macd_signal'] = 0
df.loc[(df['DIF'] > df['DEA']) & (df['DIF'].shift(1) <= df['DEA'].shift(1)), 'macd_signal'] = 1   # 金叉
df.loc[(df['DIF'] < df['DEA']) & (df['DIF'].shift(1) >= df['DEA'].shift(1)), 'macd_signal'] = -1  # 死叉

golden = df[df['macd_signal'] == 1]
dead = df[df['macd_signal'] == -1]

print("MACD 计算完成")
print(f"最新 DIF:   {df['DIF'].iloc[-1]:.2f}")
print(f"最新 DEA:   {df['DEA'].iloc[-1]:.2f}")
print(f"最新 MACD柱: {df['MACD'].iloc[-1]:.2f}")
print(f"金叉次数: {len(golden)} | 死叉次数: {len(dead)}")

# 最新信号
last_signal = df['macd_signal'].iloc[-1]
last_dif = df['DIF'].iloc[-1]
last_dea = df['DEA'].iloc[-1]
print(f"\\n当前 MACD 状态: {'DIF > DEA (多头)' if last_dif > last_dea else 'DIF < DEA (空头)'}")
""")

add_md("### 3.3 布林带 — Bollinger Bands (20日, 2倍标准差)")

add_code("""# ===== 布林带计算 =====
def compute_bollinger(series, period=20, num_std=2):
    \"\"\"布林带计算\"\"\"
    middle = series.rolling(window=period).mean()
    std = series.rolling(window=period).std()
    upper = middle + num_std * std
    lower = middle - num_std * std
    # 带宽 (波动率指标)
    bandwidth = (upper - lower) / middle * 100
    # %B (价格在布林带中的相对位置)
    percent_b = (series - lower) / (upper - lower)
    return upper, middle, lower, bandwidth, percent_b

df['BB_UPPER'], df['BB_MIDDLE'], df['BB_LOWER'], df['BB_WIDTH'], df['BB_PCTB'] = compute_bollinger(df['close'])

print("布林带计算完成")
print(f"最新上轨: ¥{df['BB_UPPER'].iloc[-1]:.2f}")
print(f"最新中轨: ¥{df['BB_MIDDLE'].iloc[-1]:.2f}")
print(f"最新下轨: ¥{df['BB_LOWER'].iloc[-1]:.2f}")
print(f"最新带宽: {df['BB_WIDTH'].iloc[-1]:.2f}%")
print(f"最新 %B:  {df['BB_PCTB'].iloc[-1]:.3f}")

# 带宽趋势判断
if df['BB_WIDTH'].iloc[-1] > df['BB_WIDTH'].rolling(20).mean().iloc[-1]:
    print("\\n当前布林带: 扩张 (波动增大)")
else:
    print("\\n当前布林带: 收窄 (波动减小)")
""")

# ============================================================
# Section 4: ATR 扩展指标
# ============================================================
add_md("## 4. 扩展指标：ATR — 平均真实波幅 (14日)")

add_code("""# ===== ATR 手动计算 =====
def compute_atr(df, period=14):
    \"\"\"ATR (Average True Range) 计算\"\"\"
    high = df['high'].values
    low = df['low'].values
    close_prev = df['close'].shift(1).values
    
    tr = np.maximum(
        np.maximum(high - low, np.abs(high - close_prev)),
        np.abs(low - close_prev)
    )
    n = len(tr)
    
    # Wilder 平滑
    atr = np.full(n, np.nan)
    atr[period] = tr[1:period+1].mean()
    for i in range(period+1, n):
        atr[i] = (atr[i-1] * (period-1) + tr[i]) / period
    
    return pd.Series(tr, index=df.index), pd.Series(atr, index=df.index)

df['TR'], df['ATR'] = compute_atr(df, period=14)

print("ATR 计算完成")
print(f"最新 TR:  ¥{df['TR'].iloc[-1]:.2f}")
print(f"最新 ATR: ¥{df['ATR'].iloc[-1]:.2f}")
print(f"ATR 均值: ¥{df['ATR'].mean():.2f}")
print(f"ATR 最大值: ¥{df['ATR'].max():.2f} (日期: {df['ATR'].idxmax().strftime('%Y-%m-%d')})")
print(f"\\nATR/收盘价比率: {df['ATR'].iloc[-1]/df['close'].iloc[-1]*100:.2f}%")

# ATR 趋势
atr_ma20 = df['ATR'].rolling(20).mean()
if df['ATR'].iloc[-1] > atr_ma20.iloc[-1]:
    print("当前 ATR 高于20日均值 → 波动率上升趋势")
else:
    print("当前 ATR 低于20日均值 → 波动率下降趋势")
""")

# ============================================================
# Section 5: 综合可视化
# ============================================================
add_md("## 5. 综合可视化")

add_md("### 5.1 收盘价走势 + 布林带")

add_code("""fig, ax = plt.subplots(figsize=(16, 6))

# 布林带区间填充
ax.fill_between(df.index, df['BB_UPPER'], df['BB_LOWER'], 
                alpha=0.12, color='#3498db', label='布林带区间')

# 各线
ax.plot(df.index, df['BB_UPPER'], color='#e74c3c', linestyle='--', linewidth=0.8, alpha=0.7, label='上轨 (UPPER)')
ax.plot(df.index, df['BB_MIDDLE'], color='#f39c12', linestyle='--', linewidth=0.8, alpha=0.7, label='中轨 (MIDDLE)')
ax.plot(df.index, df['BB_LOWER'], color='#27ae60', linestyle='--', linewidth=0.8, alpha=0.7, label='下轨 (LOWER)')
ax.plot(df.index, df['close'], color='#2d3436', linewidth=1.2, label='收盘价')

ax.set_title('中际旭创(300308) 收盘价 & 布林带 (20,2)', fontsize=16, fontweight='bold')
ax.set_ylabel('价格 (元)')
ax.legend(loc='upper left', ncol=2, fontsize=9)
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
""")

add_md("### 5.2 RSI 指标")

add_code("""fig, ax = plt.subplots(figsize=(16, 4))

ax.plot(df.index, df['RSI'], color='#2980b9', linewidth=1, label='RSI(14)')
ax.axhline(y=70, color='#e74c3c', linestyle='--', linewidth=1, alpha=0.7, label='超买线 70')
ax.axhline(y=30, color='#27ae60', linestyle='--', linewidth=1, alpha=0.7, label='超卖线 30')
ax.axhline(y=50, color='gray', linestyle=':', linewidth=0.5, alpha=0.5)

ax.fill_between(df.index, 70, df['RSI'].clip(upper=100), alpha=0.1, color='#e74c3c')
ax.fill_between(df.index, 0, df['RSI'].clip(lower=0, upper=30), alpha=0.1, color='#27ae60')

ax.set_ylim(0, 100)
ax.set_title('RSI — 相对强弱指标 (14日)', fontsize=14, fontweight='bold')
ax.set_ylabel('RSI')
ax.legend(loc='upper left', fontsize=9)
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
""")

add_md("### 5.3 MACD 指标")

add_code("""fig, ax = plt.subplots(figsize=(16, 5))

# MACD 柱状图
colors = ['#e74c3c' if v >= 0 else '#27ae60' for v in df['MACD'].fillna(0)]
ax.bar(df.index, df['MACD'].fillna(0), color=colors, alpha=0.6, width=1.5, label='MACD 柱')

# DIF 和 DEA
ax.plot(df.index, df['DIF'], color='#2c3e50', linewidth=1.2, label='DIF')
ax.plot(df.index, df['DEA'], color='#e67e22', linewidth=1.2, label='DEA')

# 零轴
ax.axhline(y=0, color='gray', linestyle='-', linewidth=0.5, alpha=0.5)

# 标注金叉/死叉
for idx in golden.index:
    ax.scatter(idx, df.loc[idx, 'DIF'], color='red', s=40, marker='^', zorder=5, alpha=0.8)
for idx in dead.index:
    ax.scatter(idx, df.loc[idx, 'DIF'], color='green', s=40, marker='v', zorder=5, alpha=0.8)

# 最近的金叉死叉加标签
if len(golden) > 0:
    last_golden = golden.index[-1]
    ax.annotate('金叉', xy=(last_golden, df.loc[last_golden, 'DIF']),
                xytext=(15, 20), textcoords='offset points',
                fontsize=10, color='red', fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='red'))
if len(dead) > 0:
    last_dead = dead.index[-1]
    ax.annotate('死叉', xy=(last_dead, df.loc[last_dead, 'DIF']),
                xytext=(15, -20), textcoords='offset points',
                fontsize=10, color='green', fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='green'))

ax.set_title('MACD — 指数平滑异同移动平均线 (12/26/9)', fontsize=14, fontweight='bold')
ax.set_ylabel('MACD')
ax.legend(loc='upper left', fontsize=9, ncol=3)
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
""")

add_md("### 5.4 ATR 波动率趋势")

add_code("""fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 8), gridspec_kw={'height_ratios': [3, 1]})

# 上图: TR 原始值
ax1.plot(df.index, df['TR'], color='#7f8c8d', linewidth=0.5, alpha=0.5, label='True Range (TR)')
ax1.plot(df.index, df['ATR'], color='#8e44ad', linewidth=1.5, label='ATR(14)')
ax1.fill_between(df.index, 0, df['ATR'], alpha=0.15, color='#8e44ad')

# 高ATR区域标记
atr_threshold = df['ATR'].mean() + df['ATR'].std()
high_atr = df[df['ATR'] > atr_threshold]
if len(high_atr) > 0:
    ax1.scatter(high_atr.index, high_atr['ATR'], color='red', s=3, alpha=0.5, zorder=5)

ax1.set_title('ATR — 平均真实波幅 (14日)', fontsize=14, fontweight='bold')
ax1.set_ylabel('价格幅度 (元)')
ax1.legend(loc='upper left', fontsize=9)
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.sca(ax1)
plt.xticks(rotation=45)

# 下图: ATR/收盘价比率
ax2.plot(df.index, df['ATR'] / df['close'] * 100, color='#d35400', linewidth=1, label='ATR/Price(%)')
ax2.set_ylabel('ATR/Price (%)')
ax2.set_xlabel('日期')
ax2.legend(loc='upper left', fontsize=9)
ax2.axhline(y=df['ATR'].mean()/df['close'].mean()*100, color='gray', linestyle='--', alpha=0.5)
ax2.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.sca(ax2)
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
""")

add_md("### 5.5 四合一综合面板")

add_code("""# ===== 四合一综合看板 =====
fig, axes = plt.subplots(4, 1, figsize=(18, 14), 
                          gridspec_kw={'height_ratios': [2, 1, 1, 1]},
                          sharex=True)

# Panel 1: 价格 + 布林带
ax = axes[0]
ax.fill_between(df.index, df['BB_UPPER'], df['BB_LOWER'], alpha=0.1, color='#3498db')
ax.plot(df.index, df['BB_UPPER'], '#e74c3c', linestyle='--', linewidth=0.6, alpha=0.6)
ax.plot(df.index, df['BB_MIDDLE'], '#f39c12', linestyle='--', linewidth=0.6, alpha=0.6)
ax.plot(df.index, df['BB_LOWER'], '#27ae60', linestyle='--', linewidth=0.6, alpha=0.6)
ax.plot(df.index, df['close'], '#2d3436', linewidth=0.8, label='收盘价')
ax.set_ylabel('价格 (元)', fontsize=10)
ax.set_title('收盘价 + 布林带', fontsize=11, fontweight='bold', loc='left')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, alpha=0.3)

# Panel 2: MACD
ax = axes[1]
colors_bar = ['#e74c3c' if v >= 0 else '#27ae60' for v in df['MACD'].fillna(0)]
ax.bar(df.index, df['MACD'].fillna(0), color=colors_bar, alpha=0.5, width=1.5)
ax.plot(df.index, df['DIF'], '#2c3e50', linewidth=1, label='DIF')
ax.plot(df.index, df['DEA'], '#e67e22', linewidth=1, label='DEA')
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.set_ylabel('MACD', fontsize=10)
ax.set_title('MACD (12/26/9)', fontsize=11, fontweight='bold', loc='left')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, alpha=0.3)

# Panel 3: RSI
ax = axes[2]
ax.plot(df.index, df['RSI'], '#2980b9', linewidth=1)
ax.axhline(70, color='#e74c3c', linestyle='--', linewidth=0.7)
ax.axhline(30, color='#27ae60', linestyle='--', linewidth=0.7)
ax.axhline(50, color='gray', linestyle=':', linewidth=0.5)
ax.fill_between(df.index, 70, 100, alpha=0.08, color='#e74c3c')
ax.fill_between(df.index, 0, 30, alpha=0.08, color='#27ae60')
ax.set_ylim(0, 100)
ax.set_ylabel('RSI', fontsize=10)
ax.set_title('RSI (14)', fontsize=11, fontweight='bold', loc='left')
ax.grid(True, alpha=0.3)

# Panel 4: ATR
ax = axes[3]
ax.plot(df.index, df['ATR'], '#8e44ad', linewidth=1.2, label='ATR(14)')
ax.fill_between(df.index, 0, df['ATR'], alpha=0.1, color='#8e44ad')
ax.set_ylabel('ATR (元)', fontsize=10)
ax.set_title('ATR (14)', fontsize=11, fontweight='bold', loc='left')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, alpha=0.3)

ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.xticks(rotation=45)

fig.suptitle('中际旭创 (300308.SZ) 技术指标综合看板', fontsize=18, fontweight='bold', y=1.01)
plt.tight_layout()
plt.show()
""")

# ============================================================
# Section 6: 总结
# ============================================================
add_md("## 6. 总结与发现")

add_code("""# ===== 当前各指标信号汇总 =====
latest = df.iloc[-1]

signals = []

# RSI
if latest['RSI'] > 70:
    signals.append({'指标': 'RSI(14)', '当前值': f"{latest['RSI']:.1f}", '信号': '⚠ 超买', '方向': '看空'})
elif latest['RSI'] < 30:
    signals.append({'指标': 'RSI(14)', '当前值': f"{latest['RSI']:.1f}", '信号': '⚠ 超卖', '方向': '看多'})
else:
    signals.append({'指标': 'RSI(14)', '当前值': f"{latest['RSI']:.1f}", '信号': '正常区间', '方向': '中性'})

# MACD
if latest['DIF'] > latest['DEA']:
    dif_dea = 'DIF > DEA (多头排列)'
    direction = '看多'
else:
    dif_dea = 'DIF < DEA (空头排列)'
    direction = '看空'
signals.append({'指标': 'MACD', '当前值': f"DIF={latest['DIF']:.1f}", '信号': dif_dea, '方向': direction})

# 布林带
if latest['close'] > latest['BB_UPPER']:
    bb_signal = '突破上轨 (超强)'
    bb_dir = '看多'
elif latest['close'] < latest['BB_LOWER']:
    bb_signal = '跌破下轨 (超弱)'
    bb_dir = '看空'
else:
    band_pos = (latest['close'] - latest['BB_LOWER']) / (latest['BB_UPPER'] - latest['BB_LOWER']) * 100
    bb_signal = f'带内 {band_pos:.0f}%'
    bb_dir = '中性'
signals.append({'指标': '布林带', '当前值': f"¥{latest['close']:.1f}", '信号': bb_signal, '方向': bb_dir})

# ATR
atr_pct = latest['ATR'] / latest['close'] * 100
signals.append({'指标': 'ATR(14)', '当前值': f"¥{latest['ATR']:.1f}", 
               '信号': f"波动率 {atr_pct:.2f}%", '方向': '—'})

# 汇总显示
summary = pd.DataFrame(signals)
display(summary.style.applymap(
    lambda x: 'color: #e74c3c; font-weight: bold' if x == '看多' else 
              ('color: #27ae60; font-weight: bold' if x == '看空' else ''),
    subset=['方向']
))
""")

add_code("""# ===== 价格走势统计 =====
print("=" * 60)
print("  中际旭创 (300308.SZ) 技术指标分析 — 总结报告")
print("=" * 60)

print(f"\\n📊 分析区间: {df.index[0].strftime('%Y-%m-%d')} ~ {df.index[-1].strftime('%Y-%m-%d')}")
print(f"📊 交易日数: {len(df)}")

print(f"\\n💰 价格概况:")
print(f"   起始价: ¥{df['close'].iloc[0]:.2f}")
print(f"   最新价: ¥{df['close'].iloc[-1]:.2f}")
total_return = (df['close'].iloc[-1] - df['close'].iloc[0]) / df['close'].iloc[0] * 100
print(f"   区间涨幅: {total_return:+.1f}%")
print(f"   最高价: ¥{df['high'].max():.2f} ({df['high'].idxmax().strftime('%Y-%m-%d')})")
print(f"   最低价: ¥{df['low'].min():.2f} ({df['low'].idxmin().strftime('%Y-%m-%d')})")

print(f"\\n📈 技术指标:")
print(f"   RSI(14): {latest['RSI']:.1f} {'(超买区)' if latest['RSI'] > 70 else '(超卖区)' if latest['RSI'] < 30 else '(正常)'}")
print(f"   MACD: DIF={latest['DIF']:.1f}, DEA={latest['DEA']:.1f}")
print(f"   布林带: 中轨=¥{latest['BB_MIDDLE']:.1f}, 带宽={latest['BB_WIDTH']:.1f}%")
print(f"   ATR(14): ¥{latest['ATR']:.1f} (占收盘价 {atr_pct:.2f}%)")

print(f"\\n📋 关键发现:")
# RSI洞察
rsi_values = df['RSI'].dropna()
overbought_days = (rsi_values > 70).sum()
oversold_days = (rsi_values < 30).sum()
print(f"   1. RSI: {overbought_days}天超买 / {oversold_days}天超卖")

# MACD洞察
print(f"   2. MACD: 共 {len(golden)} 次金叉 / {len(dead)} 次死叉")

# 成交量
max_vol_idx = df['vol'].idxmax()
print(f"   3. 最大成交量: {df['vol'].max()/10000:.0f}万手 ({max_vol_idx.strftime('%Y-%m-%d')})")

# ATR洞察
print(f"   4. ATR最高: ¥{df['ATR'].max():.1f} ({df['ATR'].idxmax().strftime('%Y-%m-%d')})")

# 波动率
returns = df['close'].pct_change().dropna()
annual_vol = returns.std() * np.sqrt(242)
print(f"   5. 年化波动率: {annual_vol*100:.1f}%")

print(f"\\n🔍 扩展学习 (更多技术指标):")
print(f"   • KDJ (随机指标): 基于高-低-收, 衡量超买超卖")
print(f"   • OBV (能量潮): 通过成交量判断资金流向")
print(f"   • CCI (商品通道指数): 衡量价格偏离统计均值")
print(f"   • WR (威廉指标): 超买超卖短线择时")
print(f"   • SAR (抛物线指标): 趋势反转预警")

print(f"\\n" + "=" * 60)
print("  数据来源: Tushare Pro | 不构成投资建议")
print("=" * 60)
""")

# 组装 notebook
nb.cells = cells

# 保存
output_dir = os.path.dirname(__file__)
filepath = os.path.join(output_dir, "300308_技术指标分析.ipynb")
with open(filepath, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print(f"Notebook saved: {filepath}")
print(f"Total cells: {len(cells)}")
